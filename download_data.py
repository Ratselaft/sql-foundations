"""
download_data.py

Downloads the 12 monthly NYC yellow taxi trip files for 2024 into data/.

Source: NYC Taxi and Limousine Commission trip record data
https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page

I skip any file that is already on disk, so this script is safe to rerun.
"""

from pathlib import Path
import shutil
import urllib.request

# I keep the year and the base URL in one place, so changing year is one edit.
trip_year = 2024
base_url = "https://d37ci6vzurychx.cloudfront.net/trip-data"
data_folder = Path(__file__).parent / "data"


def download_one_month(month_number: int) -> None:
    """I download one monthly file, unless it already exists."""
    file_name = f"yellow_tripdata_{trip_year}-{month_number:02d}.parquet"
    target_path = data_folder / file_name

    # I skip files I already have, so a rerun does not download twice.
    if target_path.exists():
        size_in_mb = target_path.stat().st_size / 1_000_000
        print(f"Already have {file_name} ({size_in_mb:.1f} MB), skipping.")
        return

    file_url = f"{base_url}/{file_name}"
    print(f"Downloading {file_name} ...")

    # I write to a temporary name first, so a broken download never
    # looks like a finished file.
    temporary_path = target_path.with_suffix(".part")
    with urllib.request.urlopen(file_url, timeout=120) as response:
        with open(temporary_path, "wb") as output_file:
            shutil.copyfileobj(response, output_file)
    temporary_path.rename(target_path)

    size_in_mb = target_path.stat().st_size / 1_000_000
    print(f"Saved {file_name} ({size_in_mb:.1f} MB)")


def main() -> None:
    # I make sure the data folder exists before downloading into it.
    data_folder.mkdir(exist_ok=True)

    # I warn about disk space before starting.
    free_space_gb = shutil.disk_usage(data_folder).free / 1_000_000_000
    print(f"Free disk space: {free_space_gb:.1f} GB. The 12 files need well under 1 GB, but leave room for the CSV in week 5.")

    for month_number in range(1, 13):
        try:
            download_one_month(month_number)
        except Exception as download_error:
            # I carry on with the other months if one fails, and report it.
            print(f"Could not download month {month_number}: {download_error}")

    total_size_mb = sum(path.stat().st_size for path in data_folder.glob("*.parquet")) / 1_000_000
    file_count = len(list(data_folder.glob("*.parquet")))
    print(f"Done: {file_count} files, {total_size_mb:.0f} MB in total.")


if __name__ == "__main__":
    main()
