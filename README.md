# 🎬 YouTube Trending Video Analyzer

**Data Analysis Essentials (DAE) / Cornerstone Project (2026–2027)**  
**Aditya University** — Department of Computer Science & Engineering (Data Science)

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![pytest](https://img.shields.io/badge/Tests-5%20Passed-brightgreen?logo=pytest&logoColor=white)

A modular, reproducible Python pipeline that analyzes Indian YouTube trending video data to uncover engagement patterns, top-performing categories and channels, and metric correlations.

---

## 📌 Project Overview

This project transforms raw YouTube trending CSV records (`IN_Trending.csv`) into cleaned datasets, statistical summaries, visual charts, and an automated analytical report. All metrics are computed directly from the dataset with zero fabricated records or mock APIs.

### Objectives
- Clean, validate, and deduplicate YouTube trending video records.
- Map numeric `categoryId` values to the 15 standard YouTube category names.
- Compute audience engagement reliably with zero-division protection.
- Analyze category-wise trends, channel-wise performance, and top 10 videos.
- Measure correlations between views, likes, comments, and engagement rate.
- Export reproducible CSV summaries, a dashboard image, and a text report.

---

## 🧮 Methodology & Formula

- **Deduplication:** Removes exact duplicate records before aggregation.
- **Numeric Coercion:** Safely converts `view_count`, `likes`, and `comment_count` to numeric values (`0` fallback for missing/invalid entries).
- **Missing Metadata:** Fills missing `channelTitle` with `"Unknown Channel"` and missing descriptions with `"No Description"`.
- **Date Parsing:** Parses `publishedAt` and `trending_date` using `errors="coerce"`.
- **Engagement Rate Formula:**
  `Engagement Rate (%) = ((Likes + Comments) / Views) × 100`
  *(Safely set to `0.0%` when `view_count <= 0` or is missing to prevent division-by-zero errors.)*

---

## 📊 Confirmed Dataset Snapshot

| Metric | Value |
| :--- | :--- |
| Total Videos | 251,202 |
| Total Channels | 4,803 |
| Total Categories | 15 |
| Total Views | 701,935,690,495 |
| Total Likes | 34,916,721,469 |
| Total Comments | 2,071,887,432 |

### Category Engagement Highlights

| Category | Average Engagement Rate |
| :--- | :--- |
| Gaming | 9.24% |
| Science & Technology | 8.78% |
| Travel & Events | 7.99% |
| Comedy | 7.78% |
| Education | 7.03% |
| Nonprofits & Activism | 6.67% |
| People & Blogs | 6.48% |
| Music | 6.26% |
| Pets & Animals | 5.73% |
| Entertainment | 4.45% |
| News & Politics | 2.21% |

### Top Videos & Correlations

- **Most Viewed & Most Commented:** BTS (방탄소년단) 'Butter' Official MV (`264,407,389` views; `6,738,565` comments)
- **Most Liked:** BTS (방탄소년단) 'Dynamite' Official MV (`16,115,240` likes)
- **Correlations:** Views vs Likes (`0.80`), Likes vs Comments (`0.62`), Views vs Comments (`0.46`), Likes vs Engagement (`0.21`), Comments vs Engagement (`0.12`), Views vs Engagement (`-0.04`).
- *Note: Correlation measures statistical association and does not imply causation.*

---

## 📈 Dashboard Preview

![YouTube Trending Video Analyzer Dashboard](outputs/final_dashboard.png)

---

## 🗂️ Repository Structure

    youtube-trending-video-analyzer/
    ├── data/
    │   └── IN_Trending.csv                                  # Raw input dataset (keep local if large)
    ├── notebooks/
    │   └── YouTube_Trending_Video_Analyzer_Review_2.ipynb   # Exploratory Colab notebook
    ├── src/
    │   ├── config.py                                        # Paths, constants & 15-category map
    │   ├── preprocess.py                                    # Loading, cleaning & engagement rate
    │   ├── analytics.py                                     # KPIs, aggregations & correlations
    │   ├── visualize.py                                     # Chart & dashboard generation
    │   └── analyze.py                                       # End-to-end CLI pipeline runner
    ├── tests/
    │   └── test_analytics.py                                # Unit tests (pytest)
    ├── outputs/
    │   ├── cleaned_youtube_data.csv                         # Deduplicated, processed dataset
    │   ├── category_analysis.csv                            # Category-wise summary metrics
    │   ├── top_channels.csv                                 # Top 10 performing channels
    │   ├── top_10_videos.csv                                # Top 10 most viewed videos
    │   ├── correlation_analysis.csv                         # Correlation matrix
    │   ├── final_dashboard.png                              # Summary visual dashboard
    │   └── final_project_report.txt                         # Plain-text analytical report
    ├── .gitignore
    ├── pytest.ini
    ├── requirements.txt
    └── README.md

---

## 🛠️ Tech Stack

- **Language:** Python 3.12
- **Data Processing:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Testing:** pytest
- **Environment:** VS Code & Google Colab

---

## 🚀 Setup & Run

    # 1. Clone the repository
    git clone https://github.com/uttammahto2025/youtube-trending-video-analyzer.git
    cd youtube-trending-video-analyzer

    # 2. Install dependencies
    pip install -r requirements.txt

    # 3. Place IN_Trending.csv inside data/ and run the pipeline
    python src/analyze.py

    # 4. Run unit tests
    pytest

---

## 📦 Generated Outputs

| File | Description |
| :--- | :--- |
| `cleaned_youtube_data.csv` | Deduplicated dataset with mapped categories and `engagement_rate` |
| `category_analysis.csv` | Video counts, views, likes, comments, and avg engagement per category |
| `top_channels.csv` | Top 10 YouTube channels ranked by performance metrics |
| `top_10_videos.csv` | Top 10 most viewed trending videos with engagement details |
| `correlation_analysis.csv` | Pearson correlation matrix for core numeric metrics |
| `final_dashboard.png` | High-resolution summary dashboard chart |
| `final_project_report.txt` | Text-based summary report of KPIs and highlights |

---

## ⚠️ Limitations & Future Scope

- Uses a static historical CSV dataset (`IN_Trending.csv`) rather than live YouTube Data API feeds.
- Focused on descriptive and exploratory analytics (no ML forecasting implemented yet).
- **Future Scope:** Interactive React + FastAPI web dashboard with drag-and-drop CSV upload, dynamic filtering, and exportable PDF reports.

---

## 👥 Team & Academic Details

| Name | Roll Number | Role |
| :--- | :--- | :--- |
| **Uttam Mahto** | 25B11DS590 | **Team Lead** |
| A. Gopi Charan Reddy | 25B11DS022 | Team Member |
| A. Balaji | 25B11DS006 | Team Member |
| N. Akhila Devi | 25B11DS370 | Team Member |

- **Project Guide:** P. Srilatha (M.Tech, Ph.D.), Assistant Professor, Dept. of IT&DS
- **HOD:** Dr. M. Rajababu, Ph.D., Associate Professor & HOD, Dept. of IT&DS
