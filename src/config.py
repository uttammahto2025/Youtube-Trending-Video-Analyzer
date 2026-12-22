"""Shared project paths and dataset schema."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

CATEGORY_MAP: dict[int, str] = {
    1: "Film & Animation",
    2: "Autos & Vehicles",
    10: "Music",
    15: "Pets & Animals",
    17: "Sports",
    19: "Travel & Events",
    20: "Gaming",
    22: "People & Blogs",
    23: "Comedy",
    24: "Entertainment",
    25: "News & Politics",
    26: "Howto & Style",
    27: "Education",
    28: "Science & Technology",
    29: "Nonprofits & Activism",
}

REQUIRED_COLUMNS = ("view_count", "likes", "comment_count")
NUMERIC_COLUMNS = REQUIRED_COLUMNS
DATE_COLUMNS = ("trending_date", "publish_time")
COLUMN_ALIASES = {
    "views": "view_count",
    "viewCount": "view_count",
    "comments": "comment_count",
    "commentCount": "comment_count",
    "category_id": "categoryId",
    "channel_title": "channelTitle",
}

OUTPUT_FILENAMES = {
    "cleaned_data": "cleaned_youtube_data.csv",
    "category_analysis": "category_analysis.csv",
    "top_channels": "top_channels.csv",
    "top_videos": "top_10_videos.csv",
    "correlation": "correlation_analysis.csv",
    "dashboard": "final_dashboard.png",
    "report": "final_project_report.txt",
}

DATASET_CANDIDATES = (
    "IN_Trending.csv",
    "IN_youtube_trending_data.csv",
)
