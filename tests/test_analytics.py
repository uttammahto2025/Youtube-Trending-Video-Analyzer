import numpy as np
import pandas as pd

from src.analytics import category_metrics, correlation_matrix
from src.config import CATEGORY_MAP
from src.preprocess import preprocess_data


def test_engagement_rate_is_zero_for_invalid_view_counts() -> None:
    data = pd.DataFrame(
        {
            "view_count": [0, -5, None, 100],
            "likes": [10, 3, 4, 10],
            "comment_count": [2, 1, 1, 5],
        }
    )

    cleaned = preprocess_data(data)

    assert cleaned["engagement_rate"].tolist() == [0.0, 0.0, 0.0, 15.0]
    assert np.isfinite(cleaned["engagement_rate"]).all()


def test_category_ids_are_mapped_and_all_categories_are_reported() -> None:
    data = preprocess_data(
        pd.DataFrame(
            {
                "categoryId": [10],
                "view_count": [100],
                "likes": [5],
                "comment_count": [2],
            }
        )
    )

    summary = category_metrics(data)

    assert data.loc[0, "category_name"] == CATEGORY_MAP[10]
    assert len(summary) == len(CATEGORY_MAP)
    assert summary.loc[CATEGORY_MAP[10], "total_videos"] == 1
    assert summary.loc[CATEGORY_MAP[1], "total_videos"] == 0


def test_preprocessing_removes_duplicate_rows() -> None:
    row = {
        "video_id": "sample-video",
        "view_count": 100,
        "likes": 8,
        "comment_count": 1,
    }
    cleaned = preprocess_data(pd.DataFrame([row, row]))

    assert len(cleaned) == 1


def test_dataset_column_aliases_are_normalized() -> None:
    cleaned = preprocess_data(
        pd.DataFrame(
            {
                "views": [100],
                "likes": [10],
                "comments": [2],
                "category_id": [10],
                "channel_title": ["Example Channel"],
            }
        )
    )

    assert cleaned.loc[0, "view_count"] == 100
    assert cleaned.loc[0, "comment_count"] == 2
    assert cleaned.loc[0, "category_name"] == CATEGORY_MAP[10]
    assert cleaned.loc[0, "channelTitle"] == "Example Channel"


def test_correlation_matrix_has_four_metrics() -> None:
    data = preprocess_data(
        pd.DataFrame(
            {
                "view_count": [100, 200, 300],
                "likes": [10, 20, 30],
                "comment_count": [2, 4, 6],
            }
        )
    )

    result = correlation_matrix(data)

    expected = ["view_count", "likes", "comment_count", "engagement_rate"]
    assert result.shape == (4, 4)
    assert result.index.tolist() == expected
    assert result.columns.tolist() == expected
