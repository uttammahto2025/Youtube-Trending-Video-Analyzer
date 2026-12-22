"""Command-line entry point for the YouTube Trending Video Analyzer."""

from __future__ import annotations

import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.analytics import (  # noqa: E402
    category_metrics,
    correlation_matrix,
    kpi_summary,
    monthly_trends,
    top_channels,
    top_videos,
)
from src.config import OUTPUT_DIR, OUTPUT_FILENAMES  # noqa: E402
from src.preprocess import load_dataset  # noqa: E402
from src.visualize import create_dashboard  # noqa: E402


def main() -> None:
    """Run the full local analysis and write the requested output files."""
    data, source_path = load_dataset()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    categories = category_metrics(data)
    channels = top_channels(data)
    videos = top_videos(data)
    monthly = monthly_trends(data)
    correlations = correlation_matrix(data)

    data.to_csv(OUTPUT_DIR / OUTPUT_FILENAMES["cleaned_data"], index=False)
    categories.to_csv(OUTPUT_DIR / OUTPUT_FILENAMES["category_analysis"])
    channels.to_csv(OUTPUT_DIR / OUTPUT_FILENAMES["top_channels"])
    videos.to_csv(OUTPUT_DIR / OUTPUT_FILENAMES["top_videos"], index=False)
    correlations.to_csv(OUTPUT_DIR / OUTPUT_FILENAMES["correlation"])

    create_dashboard(
        categories,
        channels,
        monthly,
        correlations,
        OUTPUT_DIR / OUTPUT_FILENAMES["dashboard"],
    )

    kpis = kpi_summary(data)
    report = (
        "YouTube Trending Video Analyzer - Project Report\n"
        "Aditya University | B.Tech CSE - Data Science | DAE / Cornerstone Project\n"
        "Team: Uttam Mahto, A. Gopi Charan Reddy, A. Balaji, N. Akhila Devi\n\n"
        f"Source dataset: {source_path.name}\n"
        f"Rows after duplicate removal: {kpis['rows']:,}\n"
        f"Channels: {kpis['channels']:,}\n"
        f"Categories represented: {kpis['categories']:,}\n"
        f"Total views: {kpis['total_views']:,}\n"
        f"Total likes: {kpis['total_likes']:,}\n"
        f"Total comments: {kpis['total_comments']:,}\n"
        f"Average engagement rate: {kpis['average_engagement_rate']:.4f}%\n"
    )
    (OUTPUT_DIR / OUTPUT_FILENAMES["report"]).write_text(report, encoding="utf-8")
    print(f"Analysis complete. Outputs saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
