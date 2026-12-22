# YouTube Trending Video Analyzer

Aditya University — B.Tech CSE (Data Science), DAE / Cornerstone Project  
Team: Uttam Mahto, A. Gopi Charan Reddy, A. Balaji, N. Akhila Devi

A Python-first, local analysis of YouTube trending video CSV data. The project
reports descriptive metrics only; it does not make predictions or use mock APIs.

## Project layout

```text
data/           Place the source CSV or supported ZIP here
notebooks/      Space for optional exploratory notebooks
src/            Loading, preprocessing, analysis, visualization, and CLI
outputs/        Generated CSV reports, dashboard, and text summary
tests/          Focused pytest coverage
requirements.txt
```

## Dataset

Place `IN_Trending.csv` in `data/`. The analyzer also accepts
`IN_youtube_trending_data.csv`, either directly or under an extracted subfolder
of `data/`, and a ZIP in `data/` containing either supported filename.
Required numeric columns are `view_count`, `likes`, and `comment_count`.
`categoryId`, `trending_date`/`publish_time`, `video_id`, `title`, and
`channelTitle` are used when available. Common dataset alternatives such as
`views`, `comments`, `category_id`, and `channel_title` are normalized to
those column names during preprocessing.

Engagement rate is calculated as
`((likes + comment_count) / view_count) * 100`; rows with non-positive or
missing view counts receive a rate of zero. Invalid numeric values are coerced
to missing and then set to zero. Unparseable dates remain missing and are
excluded from monthly trends.

## Install and run

```powershell
python -m pip install -r requirements.txt
python src/analyze.py
pytest
```

The CLI writes these files to `outputs/`:

- `cleaned_youtube_data.csv`
- `category_analysis.csv`
- `top_channels.csv`
- `top_10_videos.csv`
- `correlation_analysis.csv`
- `final_dashboard.png`
- `final_project_report.txt`

The category table includes all 15 YouTube category IDs in the project's
mapping; observed unmapped categories are retained as well. The dashboard is
saved before any optional interactive display. No dataset is bundled, so the
results are based only on the CSV supplied locally.
