"""Load the IBM Telco Customer Churn dataset for exploratory data analysis (EDA).

Usage:
    uv run main.py                  # read from local (download first time only)
    uv run main.py --source hub     # read from the Hugging Face cache
    uv run main.py --refresh        # re-download into local, even if present
"""

import argparse
from pathlib import Path

import pandas as pd
from huggingface_hub import hf_hub_download

HF_REPO_ID = "shourya342/telcochurn"
FILENAME = "WA_Fn-UseC_-Telco-Customer-Churn.csv"
DATA_DIR = Path(__file__).parent / "churn" / "data"
RAW_PATH = DATA_DIR / FILENAME


def load_from_hub(repo_id: str = HF_REPO_ID) -> pd.DataFrame:
    """Load the original CSV via the Hugging Face cache.

    What: Uses hf_hub_download without a local_dir, so the file lives in
    ~/.cache/huggingface. It downloads only the first time; after that it
    reads the cached copy. Returns it as a pandas DataFrame.

    Why: Keeps the project folder clean when you don't need a project-level
    copy, while still avoiding repeated downloads.
    """
    path = hf_hub_download(repo_id=repo_id, repo_type="dataset", filename=FILENAME)
    return pd.read_csv(path)


def load_from_local(refresh: bool = False, repo_id: str = HF_REPO_ID) -> pd.DataFrame:
    """Load the original, unmodified file from churn/data/, downloading it if needed.

    What: If the file is missing (or refresh=True), downloads the original
    file from the Hub, byte for byte, into churn/data/. Then reads it with
    pandas.

    Why: The raw file is the source of truth and is never modified; all
    cleaning happens in code. A project-level copy works offline and can be
    opened in other tools. Use refresh=True to replace it with a fresh copy
    from the Hub.
    """
    if refresh or not RAW_PATH.exists():
        hf_hub_download(
            repo_id=repo_id,
            repo_type="dataset",
            filename=FILENAME,
            local_dir=DATA_DIR,
            force_download=refresh,
        )
    return pd.read_csv(RAW_PATH)


def main():
    parser = argparse.ArgumentParser(description="Load the Telco Churn dataset.")
    parser.add_argument(
        "--source",
        choices=["local", "hub"],
        default="local",
        help="where to read from (default: local)",
    )
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="re-download into churn/data/ even if present",
    )
    args = parser.parse_args()

    if args.source == "hub":
        df = load_from_hub()
    else:
        df = load_from_local(refresh=args.refresh)

    print(df.shape)
    print(df.head())
    print(df["Churn"].value_counts(normalize=True))


if __name__ == "__main__":
    main()
