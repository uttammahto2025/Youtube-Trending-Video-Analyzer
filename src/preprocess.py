"""Dataset discovery, loading, and normalization."""

from __future__ import annotations

from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile, ZipFile

import numpy as np
import pandas as pd
from pandas.errors import EmptyDataError

from .config import (
    CATEGORY_MAP,
    COLUMN_ALIASES,
    DATASET_CANDIDATES,
    DATA_DIR,
    DATE_COLUMNS,
    NUMERIC_COLUMNS,
)


def resolve_dataset(data_dir: Path = DATA_DIR) -> Path:
    """Find a named CSV locally, including in ZIPs or extracted subdirectories."""
    data_dir = Path(data_dir)
    for name in DATASET_CANDIDATES:
        direct_path = data_dir / name
        if direct_path.is_file():
            return direct_path

    for name in DATASET_CANDIDATES:
        matches = sorted(data_dir.rglob(name))
        if matches:
            return matches[0]

    for archive_path in sorted(data_dir.glob("*.zip")):
        try:
            with ZipFile(archive_path) as archive:
                members = archive.namelist()
        except BadZipFile as exc:
            raise ValueError(f"Invalid dataset ZIP archive: {archive_path}") from exc
        for name in DATASET_CANDIDATES:
            matches = [member for member in members if Path(member).name.lower() == name.lower()]
            if matches:
                return archive_path

    raise FileNotFoundError(
        "Dataset not found. Put IN_Trending.csv or IN_youtube_trending_data.csv "
        "in the data/ folder, or provide a ZIP containing one of them."
    )


def _read_csv(path: Path) -> pd.DataFrame:
    if path.suffix.lower() != ".zip":
        try:
            return pd.read_csv(path, encoding="utf-8-sig")
        except EmptyDataError as exc:
            raise ValueError(f"Dataset CSV is empty: {path}") from exc

    try:
        with ZipFile(path) as archive:
            members = archive.namelist()
            csv_members = [
                member
                for name in DATASET_CANDIDATES
                for member in members
                if Path(member).name.lower() == name.lower()
            ]
            if not csv_members:
                raise FileNotFoundError(
                    f"No supported dataset CSV was found inside {path}."
                )
            with archive.open(csv_members[0]) as csv_file:
                return pd.read_csv(BytesIO(csv_file.read()), encoding="utf-8-sig")
    except BadZipFile as exc:
        raise ValueError(f"Invalid dataset ZIP archive: {path}") from exc
    except EmptyDataError as exc:
        raise ValueError(f"Dataset CSV inside ZIP is empty: {path}") from exc


def preprocess_data(data: pd.DataFrame) -> pd.DataFrame:
    """Clean a raw YouTube trending dataset and derive engagement metrics."""
    rename_map = {
        alias: canonical
        for alias, canonical in COLUMN_ALIASES.items()
        if alias in data.columns and canonical not in data.columns
    }
    if rename_map:
        data = data.rename(columns=rename_map)

    missing_columns = [column for column in NUMERIC_COLUMNS if column not in data.columns]
    if missing_columns:
        raise ValueError(
            "Dataset is missing required numeric columns: "
            + ", ".join(missing_columns)
        )

    cleaned = data.drop_duplicates().copy()
    for column in NUMERIC_COLUMNS:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce").fillna(0)

    if "categoryId" in cleaned.columns:
        category_ids = pd.to_numeric(cleaned["categoryId"], errors="coerce")
        mapped_names = category_ids.map(CATEGORY_MAP)
        if "category_name" in cleaned.columns:
            existing_names = cleaned["category_name"].fillna("Unknown")
            cleaned["category_name"] = mapped_names.fillna(existing_names)
        else:
            cleaned["category_name"] = mapped_names.fillna("Unknown")
    elif "category_name" not in cleaned.columns:
        cleaned["category_name"] = "Unknown"
    else:
        cleaned["category_name"] = cleaned["category_name"].fillna("Unknown")

    if "channelTitle" not in cleaned.columns:
        cleaned["channelTitle"] = "Unknown Channel"
    else:
        cleaned["channelTitle"] = cleaned["channelTitle"].fillna("Unknown Channel")
    if "title" not in cleaned.columns:
        cleaned["title"] = "Unknown Title"
    else:
        cleaned["title"] = cleaned["title"].fillna("Unknown Title")

    for column in DATE_COLUMNS:
        if column in cleaned.columns:
            cleaned[column] = pd.to_datetime(cleaned[column], errors="coerce", utc=True)

    valid_views = cleaned["view_count"] > 0
    rates = np.zeros(len(cleaned), dtype=float)
    rates[valid_views.to_numpy()] = (
        (cleaned.loc[valid_views, "likes"] + cleaned.loc[valid_views, "comment_count"])
        / cleaned.loc[valid_views, "view_count"]
        * 100
    )
    cleaned["engagement_rate"] = rates
    return cleaned


def load_dataset(path: Path | None = None) -> tuple[pd.DataFrame, Path]:
    """Load and preprocess a discovered or explicitly supplied CSV/ZIP dataset."""
    source_path = Path(path) if path is not None else resolve_dataset()
    return preprocess_data(_read_csv(source_path)), source_path
