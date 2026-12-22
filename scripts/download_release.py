"""v1.0.0 연구 재현 자료 다운로드·SHA-256 검증·안전한 배치 (Python 표준 라이브러리)."""
from __future__ import annotations

import argparse
import hashlib
import os
from contextlib import ExitStack
from pathlib import Path, PureWindowsPath
import shutil
import stat
import sys
import tempfile
from urllib.request import urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE_URL = "https://github.com/ksy1022/KOSPI-Return-Prediction/releases/download/v1.0.0/"
# 2026-12-22 교수님 제출본으로 만든 Release의 고정 체크섬.
PACKAGES = {
    "data.zip": "a07621776fd8bea7e4aefa8f0f13d910755eb527286342290f6e415ab6ea463f",
    "models.zip": "3fae3d8ae25ee30ef9008d60dbc88462aefbb2c2891fd18c91f8e1b00358511a",
    "outputs.zip": "deb6c4d21264a4a4116ce30fa871d8dd3eb55020dfef5fa833756e73dcec9054",
}
TEXT_CHECKOUT_EXCEPTIONS = {
    "data_manifest.csv",
    *(f"outputs/model_results/h4/{name}" for name in
      ("audit.json", "fold_table.csv", "mean_ic_tests.csv", "monthly_ic.csv", "summary.csv")),
}
CHUNK = 1024 * 1024


def digest(stream):
    h = hashlib.sha256()
    for block in iter(lambda: stream.read(CHUNK), b""):
        h.update(block)
    return h.hexdigest()


def sha256(path: Path):
    with path.open("rb") as stream:
        return digest(stream)


def verify(path: Path, expected: str):
    if not path.is_file() or path.is_symlink():
        raise ValueError(f"정상적인 ZIP 파일이 아닙니다: {path}")
    actual = sha256(path)
    if actual != expected:
        raise ValueError(
            f"SHA-256 불일치: {path}\n기대: {expected}\n실제: {actual}\n"
            "기존 파일을 자동 삭제하지 않습니다. 올바른 파일로 교체하거나 다른 --cache-dir을 사용하세요."
        )
    print(f"[검증 완료] {path.name} ({path.stat().st_size / CHUNK:.2f} MiB)", flush=True)


def get_archive(cache: Path, name: str, expected: str):
    target = cache / name
    if target.exists() or target.is_symlink():
        print(f"[기존 ZIP 사용] {target}", flush=True)
        verify(target, expected)
        return target

    print(f"[다운로드 시작] {name}", flush=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=cache, prefix=f".{name}.", suffix=".part", delete=False) as dst:
            temp = Path(dst.name)
            with urlopen(BASE_URL + name, timeout=120) as src:
                shutil.copyfileobj(src, dst, CHUNK)
        verify(temp, expected)
        if target.exists() or target.is_symlink():
            verify(target, expected)
        else:
            # 완전한 다운로드와 해시 일치 후에만 최종 이름으로 이동.
            os.replace(temp, target)
        return target
    finally:
        if temp is not None and temp.exists():
            temp.unlink()


def normalize_member(name: str):
    # Windows와 POSIX에서 모두 안전한 상대 경로만 허용.
    if not name or "\\" in name or ":" in name or name.startswith("/") or "\x00" in name:
        raise ValueError(f"허용되지 않는 ZIP 경로: {name!r}")
    parts = name.rstrip("/").split("/")
    if any(p in {"", ".", ".."} or p.endswith((" ", ".")) or PureWindowsPath(p).is_reserved()
           for p in parts):
        raise ValueError(f"허용되지 않는 ZIP 경로: {name!r}")
    return "/".join(parts)


def allowed_member(package: str, rel: str):
    prefix = package.removesuffix(".zip")
    return rel == prefix or rel.startswith(prefix + "/") or (
        package == "data.zip" and rel == "data_manifest.csv"
    ) or (
        package == "outputs.zip" and rel == "predictions_self_test.csv"
    )


def check_destination(root: Path, rel: str):
    parts = rel.split("/")
    current = root
    for i, part in enumerate(parts):
        current = current / part
        if current.is_symlink() or getattr(current, "is_junction", lambda: False)():
            raise ValueError(f"심볼릭 링크·정션을 통한 배치 금지: {current}")
        if current.exists() and i < len(parts) - 1 and not current.is_dir():
            raise ValueError(f"상위 경로가 디렉터리가 아닙니다: {current}")
    return current


def same_checkout_text(existing: Path, archive: ZipFile, info):
    # Git의 CRLF/LF, UTF-8 BOM 차이만 있을 수 있는 기존 추적 파일에 한정.
    if existing.stat().st_size > 5 * CHUNK or info.file_size > 5 * CHUNK:
        return False
    try:
        a = existing.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")
        b = archive.read(info).decode("utf-8-sig").replace("\r\n", "\n")
        return a == b
    except UnicodeDecodeError:
        return False


def install_archives(root: Path, packages: dict[str, Path]):
    root = root.resolve()
    seen = set()
    to_copy = []
    conflicts = []
    identical = 0
    checkout_equal = 0

    # 모든 ZIP을 미리 검사하고 충돌이 하나라도 있으면 어떤 연구 파일도 복사하지 않음.
    with ExitStack() as stack:
        for name, path in packages.items():
            archive = stack.enter_context(ZipFile(path))
            for info in archive.infolist():
                rel = normalize_member(info.filename)
                if not allowed_member(name, rel) or stat.S_ISLNK(info.external_attr >> 16):
                    raise ValueError(f"허용되지 않는 ZIP 항목: {name}: {rel}")
                target = check_destination(root, rel)
                if info.is_dir():
                    if target.exists() and not target.is_dir():
                        raise ValueError(f"디렉터리 경로 충돌: {rel}")
                    continue
                if rel == name.removesuffix(".zip"):
                    raise ValueError(f"최상위 폴더와 같은 이름의 파일: {rel}")
                key = rel.casefold()
                if key in seen:
                    raise ValueError(f"중복 ZIP 경로: {rel}")
                seen.add(key)
                if not target.exists():
                    to_copy.append((rel, archive, info))
                    continue
                if not target.is_file():
                    conflicts.append(rel)
                    continue
                with archive.open(info) as source:
                    expected = digest(source)
                if target.stat().st_size == info.file_size and sha256(target) == expected:
                    identical += 1
                elif rel in TEXT_CHECKOUT_EXCEPTIONS and same_checkout_text(target, archive, info):
                    checkout_equal += 1
                else:
                    conflicts.append(rel)
        if conflicts:
            raise ValueError(
                "기존 파일 내용이 Release와 다릅니다. 덮어쓰지 않고 중단합니다.\n"
                + "\n".join(f"  - {rel}" for rel in conflicts[:30])
                + (f"\n  ... 외 {len(conflicts)-30}개" if len(conflicts) > 30 else "")
                + "\n재실행 산출물은 변경될 수 있으므로 원본 확인이 필요하면 새 Clone에서 실행하세요."
            )

        # ZIP 내 파일 경로가 다른 파일의 상위 경로인 경우도 사전에 차단.
        for rel in seen:
            parts = rel.split("/")
            if any("/".join(parts[:i]) in seen for i in range(1, len(parts))):
                raise ValueError(f"ZIP 파일/디렉터리 경로 충돌: {rel}")

        print(f"[배치 계획] 신규 {len(to_copy)} / 바이트 일치 {identical} / 줄바꿈 등만 다름 {checkout_equal}", flush=True)
        for rel, archive, info in to_copy:
            target = check_destination(root, rel)
            target.parent.mkdir(parents=True, exist_ok=True)
            # 'xb'로 이미 존재하는 파일은 절대 덮어쓰지 않음.
            created = False
            try:
                with target.open("xb") as dst:
                    created = True
                    with archive.open(info) as src:
                        shutil.copyfileobj(src, dst, CHUNK)
            except BaseException:
                if created:
                    target.unlink(missing_ok=True)
                raise
    return len(to_copy), identical, checkout_equal


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache-dir", type=Path, default=ROOT / ".release-cache" / "v1.0.0",
                        help="ZIP 저장 위치 또는 기존 Release ZIP 폴더")
    parser.add_argument("--verify-only", action="store_true",
                        help="ZIP 다운로드 및 SHA-256 검증만 수행, 프로젝트 파일을 배치하지 않음")
    args = parser.parse_args(argv)
    try:
        cache = args.cache_dir.expanduser().resolve()
        cache.mkdir(parents=True, exist_ok=True)
        packages = {name: get_archive(cache, name, expected) for name, expected in PACKAGES.items()}
        if args.verify_only:
            print("[완료] ZIP 3개 SHA-256 일치. 프로젝트 파일 배치는 수행하지 않았습니다.")
            return 0
        copied, identical, checkout_equal = install_archives(ROOT, packages)
        print(f"[완료] 신규 {copied} / 바이트 일치 {identical} / 줄바꿈 등만 다름 {checkout_equal}")
        print("예측 실행: python -B -X utf8 -m src.run_pipeline --preset predict --execute")
        return 0
    except (Exception, KeyboardInterrupt) as exc:
        print(f"[중단] {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
