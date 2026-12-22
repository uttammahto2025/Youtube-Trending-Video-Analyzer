"""Aggregate metrics for the YouTube trending dataset."""

from __future__ import annotations

import pandas as pd

from .config import CATEGORY_MAP

CORRELATION_COLUMNS = (
    "view_count",
    "likes",
    "comment_count",
    "engagement_rate",
)


def kpi_summary(data: pd.DataFrame) -> dict[str, int | float]:
    """Return dataset-level totals and counts for the project report."""
    return {
        "rows": int(len(data)),
        "channels": int(data["channelTitle"].nunique()),
        "categories": int(data["category_name"].nunique()),
        "total_views": int(data["view_count"].sum()),
        "total_likes": int(data["likes"].sum()),
        "total_comments": int(data["comment_count"].sum()),
        "average_engagement_rate": float(data["engagement_rate"].mean())
        if not data.empty
        else 0.0,
    }


def category_metrics(data: pd.DataFrame) -> pd.DataFrame:
    """Summarize every mapped category, plus any observed unknown categories."""
    grouped = data.groupby("category_name", dropna=False).agg(
        total_videos=("category_name", "size"),
        total_views=("view_count", "sum"),
        avg_views=("view_count", "mean"),
        avg_likes=("likes", "mean"),
        avg_comments=("comment_count", "mean"),
        avg_engagement_rate=("engagement_rate", "mean"),
    )
    category_names = list(CATEGORY_MAP.values())
    category_names.extend(
        sorted(name for name in grouped.index if name not in category_names)
    )
    summary = grouped.reindex(category_names).rename_axis("category_name")
    summary["total_videos"] = summary["total_videos"].fillna(0).astype(int)
    summary["total_views"] = summary["total_views"].fillna(0)
    return summary


def top_channels(data: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    """Rank channels by number of trending video rows, then total views."""
    return (
        data.groupby("channelTitle")
        .agg(
            total_videos=("channelTitle", "size"),
            total_views=("view_count", "sum"),
            avg_views=("view_count", "mean"),
            avg_engagement_rate=("engagement_rate", "mean"),
        )
        .sort_values(
            ["total_videos", "total_views"], ascending=[False, False], kind="stable"
        )
        .head(limit)
    )


def top_videos(data: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    """Return the most-viewed video rows and their available descriptive fields."""
    columns = [
        column
        for column in (
            "video_id",
            "title",
            "channelTitle",
            "category_name",
            "view_count",
            "likes",
            "comment_count",
            "engagement_rate",
        )
        if column in data.columns
    ]
    return data.sort_values("view_count", ascending=False, kind="stable").loc[
        :, columns
    ].head(limit)


def monthly_trends(data: pd.DataFrame) -> pd.DataFrame:
    """Aggregate trending video rows by month using trending or publish date."""
    date_column = next(
        (column for column in ("trending_date", "publish_time") if column in data),
        None,
    )
    if date_column is None:
        return pd.DataFrame(
            columns=["total_videos", "avg_views", "avg_engagement_rate"]
        ).rename_axis("month")

    dates = pd.to_datetime(data[date_column], errors="coerce", utc=True)
    monthly_data = data.loc[dates.notna()].copy()
    if monthly_data.empty:
        return pd.DataFrame(
            columns=["total_videos", "avg_views", "avg_engagement_rate"]
        ).rename_axis("month")

    monthly_data["month"] = dates.loc[dates.notna()].dt.strftime("%Y-%m")
    return (
        monthly_data.groupby("month")
        .agg(
            total_videos=("month", "size"),
            avg_views=("view_count", "mean"),
            avg_engagement_rate=("engagement_rate", "mean"),
        )
        .sort_index()
    )


def correlation_matrix(data: pd.DataFrame) -> pd.DataFrame:
    """Compute pairwise correlations with a stable four-variable output shape."""
    return data.loc[:, list(CORRELATION_COLUMNS)].corr()
