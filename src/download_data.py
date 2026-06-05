import urllib.request

from utils import RAW_DIR, ensure_dirs

BASE_URL = "https://raw.githubusercontent.com/jfjelstul/worldcup/master/data-csv"
FILES = [
    "tournaments.csv",
    "matches.csv",
    "goals.csv",
    "bookings.csv",
    "penalty_kicks.csv",
    "teams.csv",
]


def download_file(filename: str) -> None:
    url = f"{BASE_URL}/{filename}"
    output_path = RAW_DIR / filename
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = response.read()
    output_path.write_bytes(data)
    print(f"Downloaded {filename}: {len(data):,} bytes")


def main() -> None:
    ensure_dirs()
    for filename in FILES:
        download_file(filename)


if __name__ == "__main__":
    main()
