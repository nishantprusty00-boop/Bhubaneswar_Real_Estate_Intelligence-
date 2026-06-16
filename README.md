# Bhubaneswar Micro-Market Opportunity Scorecard

> A data-driven web dashboard that ranks **20 Bhubaneswar residential localities** by investment opportunity — combining market data, weighted scoring, interactive visualisations, and an AI analyst chat.

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-5.22%2B-3D4FF1?logo=plotly&logoColor=white)](https://plotly.com/python/)
[![Groq](https://img.shields.io/badge/Groq-AI%20Chat-orange)](https://groq.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## Authors

This project is a collaborative effort by:

| | |
|---|---|
| **Nishant Prusty** | Co-author |
| **Pratik Dash** | Co-author |

---

## Overview

Buying residential property in a fast-growing city means comparing dozens of micro-markets — each with different prices, growth rates, infrastructure, and risk. This dashboard turns that complexity into a single **Opportunity Score (0–100)** so investors can see at a glance where to dig deeper.

**Live workflow:** load data → score localities → explore charts → ask the AI analyst follow-up questions.

### What you can do

| Tab | Description |
|-----|-------------|
| **Scorecard** | Filter by tier (HIGH / MEDIUM / WATCH), browse ranked table, bar chart, and sensitivity analysis |
| **Compare** | Pick 2–3 localities and compare them on a radar chart + parameter table |
| **Explore** | Filter by price, appreciation %, and tier — scatter matrix + geographic map |
| **AI Chat** | ChatGPT-style Q&A powered by Groq — ask about value, rankings, or price bands |

---

## Tech Stack

| Layer | Technology | Role |
|-------|------------|------|
| **Language** | Python 3.11+ | Core logic and data processing |
| **Web UI** | [Streamlit](https://streamlit.io/) | Interactive dashboard, tabs, metrics, chat |
| **Data** | [Pandas](https://pandas.pydata.org/) | DataFrames, filtering, table styling |
| **Charts** | [Plotly Express / Graph Objects](https://plotly.com/python/) | Bar, radar, scatter, and map visualisations |
| **Maps** | Plotly + OpenStreetMap | Free map tiles — no API key required |
| **AI** | [Groq API](https://groq.com/) · `llama-3.1-8b-instant` | Free-tier natural-language analyst chat |
| **Config** | [python-dotenv](https://github.com/theskumar/python-dotenv) | Secure `.env` loading for API keys |
| **Styling** | Custom CSS (`assets/style.css`) | Navy / teal / amber brand palette |

### Architecture

```
┌─────────────────────────────────────────────────────────┐
│                      app.py (Streamlit UI)              │
├──────────┬──────────┬──────────┬──────────┬───────────┤
│ data.py  │scoring.py│ charts.py│ ai_chat  │ style.css │
│ (dataset)│(weights) │ (Plotly) │  (Groq)  │  (theme)  │
└──────────┴──────────┴──────────┴──────────┴───────────┘
```

Flat, modular layout — no classes, no database, no frontend framework. Each file stays under ~150 lines.

---

## Scoring Model

Six parameters are min-max normalised to 0–10, then combined with fixed weights:

| Parameter | Weight | What it measures |
|-----------|--------|------------------|
| Price Appreciation | 25% | Annual % price growth |
| Affordability | 20% | Lower ₹/sqft scores higher |
| Infrastructure | 20% | Roads, connectivity, civic amenities |
| Current Price Value | 15% | Growth relative to price level |
| Demand Growth | 10% | Buyer interest and market activity |
| Future Development | 10% | Upcoming projects and zone potential |

**Tier classification**

| Tier | Colour | Meaning |
|------|--------|---------|
| HIGH | Teal `#0D7C6E` | Strong opportunity — priority markets |
| MEDIUM | Amber `#C47D0E` | Selective — evaluate case by case |
| WATCH | Red `#B03A2E` | Caution — limited upside or high risk |

**Top 3 localities (May 2026):** Tamando (78.3) · Jatni (77.6) · Damana (76.3)

---

## Project Structure

```
├── app.py                  # Main Streamlit entry point
├── data.py                 # 20-locality dataset + tier colours
├── scoring.py              # Normalisation, weighted scores, sensitivity
├── charts.py               # Plotly charts + layman explanations
├── ai_chat.py              # Groq AI chat integration
├── requirements.txt        # Python dependencies
├── .env                    # API keys (local only — not committed)
├── .gitignore
├── README.md
└── assets/
    └── style.css           # Custom Streamlit theme
```

---

## Quick Start

### Prerequisites

- Python **3.11**, **3.12**, or **3.13**
- A free [Groq API key](https://console.groq.com/) (for AI Chat tab)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/bhubaneswar-reo-scorecard.git
cd bhubaneswar-reo-scorecard
```

### 2. Create a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python -m venv .venv
source .venv/bin/activate
```

> If PowerShell blocks activation: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> **Python 3.13 note:** Use `pandas>=2.2.3` (already in `requirements.txt`). Older pinned versions may fail to build on Windows.

### 4. Set up environment variables

Copy the example file and add your own key (never commit `.env`):

```bash
cp .env.example .env   # Windows: copy .env.example .env
```

Edit `.env`:

```env
GROQ_API_KEY=your_free_groq_key_here
```

> **Security:** `.env` is listed in `.gitignore` and must stay local only. If a key is ever exposed, revoke it immediately at [console.groq.com](https://console.groq.com/) and create a new one.

### 5. Run the app

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## Data Sources

Market data compiled from publicly available listings and planning documents (May 2026):

99acres · MagicBricks · Housing.com · OdishaRERA · BDA Master Plan

---

## Screenshots

> Add screenshots after deployment — Scorecard, Compare radar, Explore map, and AI Chat tabs.

---

## Contributing

Contributions from **Nishant Prusty** and **Pratik Dash** are welcome. To suggest improvements:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## License

This project is open source under the [MIT License](LICENSE).

---

<p align="center">
  Built with Python & Streamlit · Bhubaneswar, India · May 2026<br>
  <strong>Nishant Prusty</strong> & <strong>Pratik Dash</strong>
</p>
