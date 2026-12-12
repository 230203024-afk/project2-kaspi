[README.md](https://github.com/user-attachments/files/36262039/README.md)
# Kaspi Delivery 2026: Seller Contribution Profitability

**Data Analytics — Project 2, Task 2**  
**Student:** Nazym Kairat | **ID:** 230203024 | **Group:** 06-P

## Project overview

This project investigates how the revised Kaspi Delivery tariffs affect modeled seller order contribution. The proposed economic bottleneck is the delivery-cost calculation and pricing stage, particularly for orders worth 10,000–15,000 KZT.

The order-level dataset is **simulated**, not actual Kaspi transactions. Published tariff schedules and an approximate average purchase value of 12,400 KZT provide the real-data anchors. The simulation uses random seed 42.

## Start here

Read the [one-page business memo](memo.pdf) for the results and recommendations, then the [data note](data_note.pdf) for sources, assumptions and limitations.

## Repository contents

| File | Description |
|---|---|
| [memo.pdf](memo.pdf) | Business problem, bottleneck, hypotheses, results and advice |
| [data_note.pdf](data_note.pdf) | Data sources, simulation, cleaning, bias and limitations |
| [data_dictionary.xlsx](data_dictionary.xlsx) | Definitions, types, units, ranges and missing-value handling for 20 variables |
| [tariffs.csv](tariffs.csv) | 2025 and 2026 delivery tariff inputs and source links |
| [generate_raw.py](generate_raw.py) | Reproducible synthetic order generation, seed 42 |
| [data_raw.csv](data_raw.csv) | 6,550 raw records, 9 columns, including intentional data-quality issues |
| [data_clean.csv](data_clean.csv) | 6,311 cleaned records, 20 columns |
| [analysis.ipynb](analysis.ipynb) | Process map, cleaning, calculations, statistical tests, charts, sensitivity analysis and TOC |

## Key findings

- Orders below 5,000 KZT lose an average of 7.19 percentage points of margin, compared with 1.81 for larger orders (one-sided Welch test, p < 0.001).
- The simulated loss-making order share increases from 11.34% in 2025 to 17.18% in 2026 (chi-square = 43.5, p = 4.3e-11).
- The move to weight-based tariffs for the 10,000–15,000 KZT band accounts for 36.8% of incremental delivery cost in the four-driver decomposition, excluding the separate VAT effect.
- Both null hypotheses are rejected at the 5% significance level within the simulated sample.

## Recommendations

Prioritize the 10,000–15,000 KZT band and low-value orders when reviewing minimum viable prices, parcel weights and packaging. Pilot revised prices or bundles against a control group and monitor contribution, conversion and returns. Apply the five Theory of Constraints steps described in the notebook and reassess the constraint regularly.

## Reproduce the analysis

Download or clone the repository and run the following commands from its root directory with Python installed:

```bash
python -m pip install pandas numpy scipy matplotlib jupyter
python generate_raw.py
jupyter notebook analysis.ipynb
```

Run all notebook cells in order. The script regenerates `data_raw.csv`; the notebook regenerates `data_clean.csv` and displays the analysis. Keep `tariffs.csv` in the same directory. The CSV files use comma delimiters and UTF-8 encoding; import them with these settings if Excel does not automatically split the columns.

## Sources and limitations

- [Kaspi FY2025 results](https://ir.kaspi.kz/media/4Q__FY_2025_Presentation.pdf)
- [Kaspi Guide — 2025 delivery tariffs](https://guide.kaspi.kz/cdn/content/pay/product/documents/Magazin/Informatsiya-o-stoimosti-uslug-k-dogovoru-s-Kaspi-Magazinom-Kaspi-Dostavka.pdf)
- [Kaspi Guide — 2026 delivery tariffs](https://guide.kaspi.kz/cdn/content/pay/product/documents/Magazin/stoimost-servisa-kaspi-dostavka-s-1-1-2026.pdf)
- [Digital Business — tariff changes](https://digitalbusiness.kz/2025-12-15/kaspi-magazin-menyaet-tarifi-dostavki-dlya-prodavtsov/)
- [Finratings — tariff changes](https://finratings.kz/news/9941-kaspi-dostavka-stanet-dorozhe-kogo-zatronut-novye-tarify-s-2026-goda/)
- [Quanta — commission guide](https://quantaapp.kz/blog/komissiya-kaspi-dlya-prodavcov)

Source links are retained from the project materials. Order contribution excludes fixed overhead and income tax; it is not net profit. The simulated sample does not capture actual seller behavior, seasonality, returns or demand responses. Statistical results are not evidence of actual Kaspi seller losses. Validate with anonymized real seller data before implementing decisions.
