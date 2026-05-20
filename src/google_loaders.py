import re
import requests
import pandas as pd
from io import StringIO


def extract_google_id(url: str) -> str:
    match = re.search(r"/d/([a-zA-Z0-9-_]+)", url)
    if not match:
        raise ValueError("Invalid Google URL")
    return match.group(1)


def load_google_doc_as_text(doc_url: str) -> str:
    doc_id = extract_google_id(doc_url)
    export_url = f"https://docs.google.com/document/d/{doc_id}/export?format=txt"

    response = requests.get(export_url)
    response.raise_for_status()

    return response.text


def load_google_sheet_as_dataframe(sheet_url: str) -> pd.DataFrame:
    sheet_id = extract_google_id(sheet_url)

    gid_match = re.search(r"gid=([0-9]+)", sheet_url)
    gid = gid_match.group(1) if gid_match else "0"

    export_url = (
        f"https://docs.google.com/spreadsheets/d/{sheet_id}/export"
        f"?format=csv&gid={gid}"
    )

    response = requests.get(export_url)
    response.raise_for_status()

    return pd.read_csv(StringIO(response.text))