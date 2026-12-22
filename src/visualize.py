"""Create the project's static analysis dashboard."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def create_dashboard(
    categories: pd.DataFrame,
    channels: pd.DataFrame,
    monthly: pd.DataFrame,
    correlation: pd.DataFrame,
    output_path: Path,
    show: bool = False,
) -> None:
    """Save a four-panel dashboard, optionally displaying it after saving."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure, axes = plt.subplots(2, 2, figsize=(16, 10))

    try:
        category_plot = categories.dropna(subset=["avg_engagement_rate"]).nlargest(
            10, "avg_engagement_rate"
        )
        category_plot = category_plot.sort_values("avg_engagement_rate")
        if category_plot.empty:
            axes[0, 0].text(0.5, 0.5, "No category data", ha="center", va="center")
        else:
            axes[0, 0].barh(
                category_plot.index,
                category_plot["avg_engagement_rate"],
                color="#4472C4",
            )
        axes[0, 0].set_title("Category Engagement (Top 10)")
        axes[0, 0].set_xlabel("Average engagement rate (%)")

        if channels.empty:
            axes[0, 1].text(0.5, 0.5, "No channel data", ha="center", va="center")
        else:
            channel_plot = channels.sort_values("total_videos")
            axes[0, 1].barh(
                channel_plot.index.astype(str),
                channel_plot["total_videos"],
                color="#70AD47",
            )
        axes[0, 1].set_title("Top Channels by Trending Video Rows")
        axes[0, 1].set_xlabel("Trending video rows")

        if monthly.empty:
            axes[1, 0].text(0.5, 0.5, "No parseable date data", ha="center", va="center")
        else:
            axes[1, 0].plot(
                monthly.index.astype(str),
                monthly["avg_views"],
                marker="o",
                color="#ED7D31",
            )
            axes[1, 0].tick_params(axis="x", labelrotation=45)
        axes[1, 0].set_title("Monthly Average Views")
        axes[1, 0].set_ylabel("Average views")

        sns.heatmap(
            correlation,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            vmin=-1,
            vmax=1,
            ax=axes[1, 1],
        )
        axes[1, 1].set_title("Correlation Matrix")
        figure.suptitle("YouTube Trending Video Analyzer", fontsize=16)
        figure.tight_layout()
        figure.savefig(output_path, dpi=200, bbox_inches="tight")
        if show:
            plt.show()
    finally:
        plt.close(figure)
