
from pathlib import Path
from urllib.parse import urljoin, urlparse
from datetime import datetime

import requests
from bs4 import BeautifulSoup
import pandas as pd


# ==========================================
# KONFIGURASI PROJECT
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
DOC_DIR = BASE_DIR / "dokumentasi"

RAW_DIR.mkdir(parents=True, exist_ok=True)
DOC_DIR.mkdir(parents=True, exist_ok=True)

URL = "https://www.worldhappiness.report/data-sharing/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

logs = []


def log(message):
    print(message)
    logs.append(str(message))


def main():
    log("=" * 60)
    log("WEB SCRAPING WORLD HAPPINESS REPORT 2026")
    log("Project UAS Statistik - Kelompok 6")
    log("=" * 60)

    log(f"Waktu pengambilan: {datetime.now()}")
    log(f"Sumber: {URL}")

    # 1. Mengakses website resmi
    log("\n[1] Mengakses website...")

    response = requests.get(
        URL,
        headers=HEADERS,
        timeout=60
    )
    response.raise_for_status()

    log(f"HTTP Status: {response.status_code}")

    # Menyimpan HTML asli sebagai dokumentasi
    html_path = DOC_DIR / "halaman_sumber.html"
    html_path.write_text(response.text, encoding="utf-8")

    # 2. Parsing HTML
    log("\n[2] Membaca struktur HTML...")

    soup = BeautifulSoup(response.text, "html.parser")

    links = soup.find_all("a", href=True)

    log(f"Jumlah tautan ditemukan: {len(links)}")

    # 3. Mencari dataset edisi 2026
    log("\n[3] Mencari dataset WHR 2026...")

    candidates = {}

    for link in links:
        text = link.get_text(" ", strip=True)
        href = urljoin(response.url, link["href"])

        filename = Path(urlparse(href).path).name
        filename_lower = filename.lower()

        is_2026 = (
            "whr26" in filename_lower
            or "2026" in filename_lower
        )

        is_figure = (
            "figure" in filename_lower
            or "figure 2.1" in text.lower()
        )

        is_excel = filename_lower.endswith(".xlsx")

        if is_2026 and is_figure and is_excel:
            candidates[href] = filename

    if not candidates:
        raise RuntimeError(
            "Dataset WHR 2026 tidak ditemukan pada HTML."
        )

    if len(candidates) != 1:
        log(f"Kandidat dataset: {candidates}")
        raise RuntimeError(
            "Ditemukan beberapa kandidat. Perlu pemeriksaan."
        )

    dataset_url, filename = next(iter(candidates.items()))

    log(f"Nama file: {filename}")
    log(f"URL dataset: {dataset_url}")

    # 4. Mengunduh dataset
    log("\n[4] Mengunduh dataset...")

    download = requests.get(
        dataset_url,
        headers=HEADERS,
        timeout=120
    )
    download.raise_for_status()

    # File XLSX memiliki struktur ZIP
    if not download.content.startswith(b"PK"):
        raise RuntimeError(
            "File yang diterima bukan file XLSX yang valid."
        )

    file_path = RAW_DIR / filename
    file_path.write_bytes(download.content)

    log(f"File tersimpan: {file_path}")
    log(f"Ukuran file: {file_path.stat().st_size / 1024:.2f} KB")

    # 5. Memeriksa struktur dataset
    log("\n[5] Memeriksa isi dataset...")

    excel = pd.ExcelFile(file_path, engine="openpyxl")

    log(f"Daftar sheet: {excel.sheet_names}")

    for sheet in excel.sheet_names:

        df = pd.read_excel(excel, sheet_name=sheet)

        log("\n" + "-" * 60)
        log(f"Nama sheet: {sheet}")
        log(f"Jumlah baris: {df.shape[0]}")
        log(f"Jumlah kolom: {df.shape[1]}")

        log("\nDaftar kolom:")

        for number, column in enumerate(df.columns, start=1):
            log(f"{number}. {column}")

        log("\nContoh 5 baris pertama:")
        log(df.head().to_string(index=False))

        log("\nJumlah missing value:")
        log(df.isna().sum().to_string())

        log("\nTipe data:")
        log(df.dtypes.to_string())

    log("\n" + "=" * 60)
    log("PENGAMBILAN DATA BERHASIL")
    log("=" * 60)


if __name__ == "__main__":
    try:
        main()

    except Exception as error:
        log(f"\nERROR: {type(error).__name__}")
        log(str(error))
        raise

    finally:
        log_path = DOC_DIR / "log_scraping.txt"

        log_path.write_text(
            "\n".join(logs),
            encoding="utf-8"
        )

        print(f"\nLog tersimpan: {log_path}")
