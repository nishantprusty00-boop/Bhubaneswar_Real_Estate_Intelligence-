Bhubaneswar Residential Micro-Market Opportunity Scorecard

A data-driven scoring model for identifying the best residential investment opportunities across 20 localities in Bhubaneswar, Odisha.

---

## What This Project Does

Bhubaneswar has been growing unevenly. Some localities have already appreciated significantly — prices are high and momentum is slowing. Others are still early-stage, with infrastructure coming but not yet priced in.

Instead of relying on a single metric like current price or appreciation rate, I built a weighted scoring model across 6 parameters, each capturing a different dimension of opportunity. The model normalises all parameters to a common 0–10 scale and produces a composite Opportunity Score (0–100) for each locality — along with a tier classification (HIGH / MEDIUM / WATCH).

---

## Scope

- 20 localities across the Bhubaneswar residential market
- Original 10 (April 2026): Tamando, Patia, Trisulia, Khandagiri, Sundarpada, Nayapalli / IRC Village, Balianta, Pandra, Infocity / Chandrasekharpur, Jatni
- 10 new additions (May 2026): Gothapatna, Pokhariput, Baramunda, Mancheswar, Saheed Nagar, Kalinga Nagar, Niladri Vihar, Damana, Bhimtangi, Shastri Nagar

---

## Scoring Model

Each locality is scored across 6 parameters, then weighted to produce a final Opportunity Score.

| Parameter | Weight | Rationale |
|---|---|---|
| Price Appreciation % | 25% | Best signal of active momentum — where the market is already moving |
| Affordability Index | 20% | Lower price = higher demand ceiling — more buyers can access the market |
| Infrastructure Proximity | 20% | Biggest driver of long-term appreciation in Tier-2 cities |
| Current Price / sqft | 15% | Entry cost and competitive positioning |
| Demand Growth | 10% | Supporting signal — listing volume and activity trends |
| Future Development Potential | 10% | Forward-looking — BDA master plan zones and upcoming infrastructure |

Normalisation: All parameters are scaled to 0–10 using min-max normalisation. Price-based parameters (Price/sqft, Affordability) are inverted so that lower price = higher score.

Formula:
`Weighted Score = Σ(Normalised Parameter × Weight) × 10`  
Final scale: 0 to 100

Tier bands (20-locality dataset):
- 🟢 HIGH — Rank 1–5
- 🟡 MEDIUM — Rank 6–14
- 🔴 WATCH — Rank 15–20

---

## Data Sources

| Source | Usage |
|---|---|
| 99acres.com | Price trends, listing counts, YoY appreciation |
| MagicBricks.com | Cross-check on pricing and locality data |
| Housing.com | Additional listing and demand data |
| OdishaRERA Portal | Project registration data |
| BDA Master Plan | Future development zones |
| News archives | Infrastructure announcements, project launches |

> Infrastructure Score and Future Development Score are researcher-assessed on a 1–10 scale based on proximity to NH-16, Ring Road, Metro corridor, IT parks, AIIMS, Airport, and upcoming BDA master plan zones.

---

## Results Summary

### Top 5 — HIGH Opportunity Tier

| Rank | Locality | Score | Price/sqft | Appreciation |
|---|---|---|---|---|
| 1 | Tamando | 78.3 | ₹4,500 | 9.2% |
| 2 | Jatni | 77.6 | ₹3,900 | 8.8% |
| 3 | Damana | 76.3 | ₹4,600 | 8.6% |
| 4 | Gothapatna | 71.6 | ₹4,700 | 8.4% |
| 5 | Sundarpada | 65.5 | ₹4,800 | 8.1% |

### Key Findings

Highest opportunity zones: Tamando, Jatni, and Damana lead the scorecard — strong appreciation (8–9%+), lower prices (₹3,900–4,700/sqft), and high future development potential. All three sit along high-growth corridors (NH-16, Damana-Chandaka axis) and benefit from Bhubaneswar's outward expansion.

Premium localities are saturating: Nayapalli, Saheed Nagar, Baramunda, and Infocity score lowest despite excellent infrastructure — prices already at ₹6,500–7,500/sqft limit upside for volume development. Better suited for boutique premium or commercial plays.

New entrants to watch: Damana (#3) and Gothapatna (#4) are standout additions from the May 2026 expansion, both showing appreciation above 8% with room to grow.

Strategic takeaway: The strongest opportunity lies in localities where infrastructure is improving but not yet fully priced in. Priority zones: Tamando, Jatni, Damana, Gothapatna, Sundarpada.

---

## Project Files

```
├── Bhubaneswar_MicroMarket_Scorecard_v2.ipynb       # Analysis notebook (Python)
├── Bhubaneswar_MicroMarket_Scorecard_Expanded.xlsx  # Source data + scoring model + dashboard
└── README.md
```

### Notebook structure (`v2.ipynb`)
1. Setup — library imports and plot styling
2. Data — 20-locality dataset with all 6 raw parameters
3. EDA— descriptive statistics, parameter distribution charts, correlation matrix
4. Scoring Model — min-max normalisation, weight application, ranking
5. Visualisations— ranked bar chart, tier heatmap, bubble chart, radar chart

### Excel workbook structure
- Raw Data — source data with per-locality citations
- Scoring Model — normalised scores and weighted output for all 20 localities
- Dashboard — ranked scorecard with tier classification and strategic recommendations

---

## Tech Stack

- Python — Pandas, NumPy, Matplotlib
- Excel — data storage, scoring model, dashboard
- Data collection — manual aggregation from 99acres, MagicBricks, Housing.com, OdishaRERA, BDA Master Plan

---

## Author

**Nishant**  
BBA — Decision Science, Christ University, Bengaluru  
Data collected and analysed: April–May 2026
