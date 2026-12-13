"""Aquisição inicial e verificação contra blobs Git e manifesto local."""
import csv
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path
import sys

REV = "677e743a85f11e95c3748cd2613fd4ef847cfcca"
BASE = f"https://raw.githubusercontent.com/luanprates/nubank-challenge/{REV}/"
BLOBS = {
    "questions.md": "2b6929ebe58a123ab1cbd4d99da62e9b59e5c037",
    "rubric.md": "9ef0e1356c04f22d467746bd0f90d6d42a920fcc",
    "README.md": "004210b3cbad8f71f4b0a65f7d94229bf3aa39d3",
    "data/acquisition_train.csv": "3f33ef7038881f9329ac54c32ffc0436a65fda13",
    "data/acquisition_test.csv": "d13b4aa0eddbfe2fd0d3e30e60cc1a14cfb7ca46",
}
MANIFEST = Path("data/metadata/sources.json")


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_blob(path, expected):
    h = hashlib.sha1(f"blob {path.stat().st_size}\0".encode())
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            h.update(block)
    if h.hexdigest() != expected:
        raise ValueError(f"Blob divergente em {path}")


def download(url, path):
    subprocess.run(["curl.exe", "--fail", "--location", "--proto", "=https",
                    "--retry", "2", "--max-time", "180", "-o", str(path),
                    "--silent", "--show-error", url], check=True)


def acquire():
    records = {}
    for remote, blob in BLOBS.items():
        folder = "data/raw" if remote.startswith("data/") else "references/dataset_documentation"
        dest = Path(folder) / Path(remote).name
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            with tempfile.TemporaryDirectory(dir=".cache/tmp") as tmp:
                part = Path(tmp) / "download"
                download(BASE + remote, part)
                verify_blob(part, blob)
                part.rename(dest)
        verify_blob(dest, blob)
        dest.chmod(0o444)
        item = dict(url=BASE+remote, blob=blob, bytes=dest.stat().st_size, sha256=sha(dest))
        if dest.suffix == ".csv":
            with dest.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.reader(stream)
                item["columns"] = next(reader)
                item["rows"] = sum(1 for _ in reader)
        records[dest.as_posix()] = item
        print(dest, item["sha256"], item.get("rows"), flush=True)
    if MANIFEST.exists():
        if json.loads(MANIFEST.read_text("utf8")) != records:
            raise ValueError("Manifesto divergente")
    else:
        with MANIFEST.open("x", encoding="utf8", newline="\n") as out:
            json.dump(records, out, indent=2)
            out.write("\n")


if __name__ == "__main__":
    acquire()
    if "--compare" in sys.argv:
        url = "https://dl.dropboxusercontent.com/s/xn2a4kzf0zer0xu/acquisition_train.csv?dl=0"
        h = hashlib.sha256()
        with subprocess.Popen(["curl.exe", "-fsSL", "--proto", "=https", "--max-time", "120", url],
                              stdout=subprocess.PIPE) as proc:
            for chunk in iter(lambda: proc.stdout.read(1048576), b""):
                h.update(chunk)
            if proc.wait() or h.hexdigest() != sha(Path("data/raw/acquisition_train.csv")):
                raise SystemExit("Falha na consulta ou divergência do Dropbox")
            print("Dropbox confirmado", h.hexdigest())
