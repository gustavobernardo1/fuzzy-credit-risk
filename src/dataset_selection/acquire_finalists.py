"""Aquisição verificada das bases finalistas abertas (UCI ID 350 e UCI ID 573) e registro de integridade."""
import hashlib
import json
import subprocess
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

RAW_DIR = Path("data/raw/stage02_candidates")
MANIFEST = Path("data/metadata/stage02_sources.json")

SOURCES = {
    "uci_default_credit_card": {
        "name": "Default of Credit Card Clients (UCI ID 350)",
        "doi": "10.24432/C55S3H",
        "license": "CC BY 4.0",
        "origin_paper": "Yeh, I.-C., & Lien, C.-H. (2009). Expert Systems with Applications, 36(2), 2473-2480. DOI: 10.1016/j.eswa.2007.12.020",
        "repository_url": "https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients",
        "files": {
            "default_of_credit_card_clients.csv": "https://archive.ics.uci.edu/static/public/350/data.csv",
            "default_of_credit_card_clients.zip": "https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip",
        },
    },
    "uci_south_german_credit": {
        "name": "South German Credit (UCI ID 573)",
        "doi": "10.24432/C5QG88",
        "license": "CC BY 4.0",
        "origin_paper": "Grömping, U. (2019). South German Credit Data: Correcting a Widely Used Data Set. Report 4/2019, Beuth University of Applied Sciences Berlin.",
        "repository_url": "https://archive.ics.uci.edu/dataset/573/south+german+credit+update",
        "files": {
            "south_german_credit_update.zip": "https://archive.ics.uci.edu/static/public/573/south+german+credit+update.zip",
        },
    },
}

ACCESS_IMPEDIMENTS = {
    "fico_heloc": {
        "name": "FICO HELOC — Explainable Machine Learning Challenge (2018)",
        "official_url": "https://community.fico.com/s/explainable-machine-learning-challenge",
        "status": "impedido_acesso_oficial",
        "reason": (
            "A página oficial do desafio na FICO Community redireciona com HTTP 301 para comunicado de imprensa genérico; "
            "a distribuição original exigia cadastro e aceite explícito de Data Usage Agreement (DUA) sem licença de redistribuição aberta confirmada. "
            "Conforme política metodológica do projeto, não foram utilizados espelhos de terceiros para contornar o DUA."
        ),
    },
    "home_credit_default_risk": {
        "name": "Home Credit Default Risk (Kaggle, 2018)",
        "official_url": "https://www.kaggle.com/competitions/home-credit-default-risk/data",
        "status": "impedido_acesso_e_escala",
        "reason": (
            "Exige autenticação Kaggle e aceite explícito das regras da competição; além disso, o pacote completo soma ~2,6 GB descomprimidos em 7 tabelas relacionais, "
            "excedendo a restrição de parcimônia de armazenamento desta etapa de triagem."
        ),
    },
    "give_me_some_credit": {
        "name": "Give Me Some Credit (Kaggle, 2011)",
        "official_url": "https://www.kaggle.com/competitions/GiveMeSomeCredit/data",
        "status": "impedido_acesso_oficial",
        "reason": "Exige autenticação Kaggle e aceite explícito das regras da competição.",
    },
    "bondora_p2p": {
        "name": "Bondora Peer-to-Peer Lending Public Reports",
        "official_url": "https://www.bondora.com/marketing/media/LoanData.zip",
        "status": "impedido_http_403",
        "reason": "Endpoint público oficial redireciona (302) para files.bondora.com e retorna HTTP 403 Forbidden.",
    },
}


def sha256_file(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def download_https(url: str, dest: Path) -> None:
    subprocess.run(
        [
            "curl.exe",
            "--fail",
            "--location",
            "--proto",
            "=https",
            "--retry",
            "2",
            "--max-time",
            "180",
            "-o",
            str(dest),
            "--silent",
            "--show-error",
            url,
        ],
        check=True,
    )


def acquire_all() -> dict:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    Path(".cache/tmp").mkdir(parents=True, exist_ok=True)
    existing = json.loads(MANIFEST.read_text("utf-8")) if MANIFEST.exists() else None

    manifest = {
        "stage": "02",
        "acquired_utc": (
            existing["acquired_utc"]
            if existing
            else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        ),
        "datasets": {},
        "access_impediments": ACCESS_IMPEDIMENTS,
    }

    for key, spec in SOURCES.items():
        ds_dir = RAW_DIR / key
        ds_dir.mkdir(parents=True, exist_ok=True)
        ds_record = {
            "name": spec["name"],
            "doi": spec["doi"],
            "license": spec["license"],
            "origin_paper": spec["origin_paper"],
            "repository_url": spec["repository_url"],
            "files": {},
        }

        for fname, url in spec["files"].items():
            dest = ds_dir / fname
            if not dest.exists():
                with tempfile.TemporaryDirectory(dir=".cache/tmp") as tmp:
                    part = Path(tmp) / fname
                    download_https(url, part)
                    part.replace(dest)
                dest.chmod(0o444)

            digest = sha256_file(dest)
            if existing:
                expected = existing["datasets"][key]["files"][fname]["sha256"]
                if digest != expected:
                    raise ValueError(f"SHA-256 divergente em {dest}: {digest} != {expected}")

            file_info = {
                "url": url,
                "path": dest.as_posix(),
                "bytes": dest.stat().st_size,
                "sha256": digest,
            }

            if dest.suffix == ".zip":
                extract_dir = ds_dir / "extracted"
                extract_dir.mkdir(parents=True, exist_ok=True)
                extracted_entries = {}
                with zipfile.ZipFile(dest, "r") as zf:
                    for member in zf.infolist():
                        if member.is_dir():
                            continue
                        safe_name = Path(member.filename).name
                        out_path = extract_dir / safe_name
                        if not out_path.exists():
                            with zf.open(member, "r") as src, out_path.open("wb") as dst:
                                dst.write(src.read())
                            out_path.chmod(0o444)
                        extracted_entries[safe_name] = {
                            "path": out_path.as_posix(),
                            "bytes": out_path.stat().st_size,
                            "sha256": sha256_file(out_path),
                        }
                file_info["extracted"] = extracted_entries

            ds_record["files"][fname] = file_info
            print(f"[OK] {dest.as_posix()} | {file_info['bytes']} bytes | {digest}", flush=True)

        manifest["datasets"][key] = ds_record

    if existing:
        if existing["datasets"] != manifest["datasets"]:
            raise ValueError("Manifesto stage02_sources.json diverge dos arquivos atuais.")
    else:
        MANIFEST.parent.mkdir(parents=True, exist_ok=True)
        MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    return manifest


if __name__ == "__main__":
    acquire_all()
