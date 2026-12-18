# Reducing Late Deliveries at SwiftHaul Logistics

**AReL Data Science & Machine Learning Programme: Python Portfolio Project**
Industry: Logistics & Supply Chain | Author: Mandela Chalingi Lotilo | December 2026

> **Synthetic data disclosure.** SwiftHaul Logistics Ltd is a **fictional** company. Every dataset in this repository was generated artificially with AI assistance and the Python script in [`src/generate_logistics_data.py`](src/generate_logistics_data.py). All findings describe the simulated dataset only. They must not be read as the performance of any real company.

---

## 1. Project overview

SwiftHaul is a fictional mid-sized courier and freight company based in Nairobi, Kenya. It moves parcels and freight between Nairobi, Mombasa, Nakuru, Kisumu, Eldoret and other towns using motorbikes, vans, light trucks and heavy trucks. Each shipment is sold at one of three service levels (Express, Standard, Economy), and each service level carries a promised delivery time.

Management believes late deliveries are getting worse. Late deliveries lead to refunds, complaints, lost contracts and reputational damage.

This project is an end-to-end Python analysis that finds **where, when and why shipments miss their promised delivery time, and what to change first.**

## 2. Objectives

1. Measure the overall late-delivery rate and how it changes over time.
2. Identify which routes, service levels, vehicles, drivers and periods are most associated with lateness.
3. Quantify the link between lateness and external factors (weather, season, congestion) and internal factors (vehicle age, driver experience).
4. Understand the stated reasons for delays.
5. Recommend practical, evidence-based actions to reduce late deliveries.

**Definition used throughout:** a shipment is *late* if it was delivered after its promised delivery time. *Delay* = actual minus promised delivery time.

## 3. Analytical questions

| # | Question |
|---|----------|
| Q1 | What is the overall late rate, and how has it changed over time? |
| Q2 | Which routes and destinations are late most often? |
| Q3 | How does lateness differ by service level? |
| Q4 | How do season, day of week and weather affect lateness? |
| Q5 | Are vehicle age/type and driver experience linked to lateness? |
| Q6 | What reasons are logged for delays? |
| Q7 | Do customer types differ in how often their shipments arrive late? |
| Q8 | How long are the delays, and are there anomalies? |

## 4. Key findings

Scope: **11,437 delivered shipments**, January 2024 to November 2026, 13 routes, 30 vehicles, 40 drivers.

- **More than one in five deliveries is late, and the rate is rising.** 22.2% overall (2,539 of 11,437). The late rate was 19.1% in Jan to Nov 2024, 20.5% in 2025 and 25.7% in 2026. The median delay of a late shipment is 3.8 hours (average 4.8 hours).
- **Congestion-prone routes are late far more often.** 25.6% late on the 5 congestion-prone routes against 15.5% on the other 8. Nakuru (26.6%), Nairobi intra-city (26.0%) and Mombasa (25.7%) are the highest. Mombasa has the longest delays (6.4 hours on average when late).
- **Express is late most often** (32.8%, against 19.9% for Standard and 17.4% for Economy), even though its promised window is the shortest (4-hour median, against 5 hours for Standard and 6 hours for Economy).
- **Weather and season matter.** Heavy rain 33.5% late against 20.7% in clear weather. Nov to Dec 27.9% against 20.9% for Jan to Oct.
- **New drivers and older vehicles go with more late deliveries.** Drivers under 2 years of experience are late 30.6% of the time, against about 20% for drivers with 5+ years. Vehicles aged 11+ years are late 27.0% of the time, against 19.5% for vehicles aged 0 to 5 years. Contract and permanent drivers perform the same (22.2% each).
- **Traffic is the leading logged cause of delay** (38.8% of 2,312 logged incidents), ahead of vehicle breakdowns (18.5%) and bad weather (12.1%). On congestion-prone routes 45.0% of incidents cite traffic. On other routes breakdowns lead (23.1%).

## 5. Recommendations

| Recommendation | Finding behind it | Who acts |
|---|---|---|
| Add buffer time to promised delivery on the 5 congestion-prone routes and in Nov to Dec | 25.6% vs 15.5% late; Nov to Dec 27.9% vs 20.9% | Operations planning with Sales |
| Review Express promise times against what the network can deliver | Express 32.8% late vs 17.4% to 19.9% | Commercial and product team |
| Pair drivers under 2 years with experienced drivers; coach the 6 drivers above 30% late | 30.6% late under 2 years vs about 20% at 5+ years | Operations and driver managers |
| Prioritise maintenance or replacement of vehicles aged 11+ years | 27.0% late vs 19.5% for 0 to 5 years | Fleet manager |
| Plan dispatch around rain forecasts | Heavy rain 33.5% vs 20.7% in clear weather | Dispatch team |

## 6. Limitations

- **The data is synthetic.** Patterns reflect the assumptions used to generate it, not real operations.
- Only 13 routes, 30 vehicles and 40 drivers are modelled. Fuel prices, strikes, customs and shift patterns are absent.
- The analysis shows **association, not proven cause**. Several factors (rain, congestion, season) overlap.
- Shipments with missing or impossible delivery times were excluded from lateness measures.
- Weather is missing for 245 delivered shipments, and delay reasons are logged for 85.3% of late shipments.

**Possible next steps:** a logistic regression to estimate the effect of each factor on the chance of being late, a dashboard for operations managers, and testing the recommendations on real company data.

## 7. Dataset

The data is split into six related tables, generated by `src/generate_logistics_data.py` (random seed `42`, so the output is reproducible).

| File | Rows (raw) | Description |
|---|---|---|
| `shipments.csv` | 12,120 | Core table: customer, route, vehicle, driver, service level, weight, value, fee, weather, pickup, promised and actual delivery times, status |
| `customers.csv` | 404 | Customer ID, name, type (Corporate / SME / Individual), town, sign-up date |
| `drivers.csv` | 40 | Driver ID, name, hire date, licence class, employment type |
| `vehicles.csv` | 30 | Vehicle type, capacity, year of manufacture, last service date, fuel type |
| `routes.csv` | 13 | Origin hub, destination town, distance (km), congestion-prone flag |
| `delay_incidents.csv` | 2,364 | Logged delay reason, who reported it, hours reported |

Tables link through `customer_id`, `route_id`, `vehicle_id`, `driver_id` and `shipment_id`.

### Data quality issues built in on purpose

As the project brief requires, the generator injects realistic problems that the cleaning step has to find and fix:

- Inconsistent status labels (case and stray spaces) and inconsistent town spelling (`nairobi`, `NAKURU`, `Nbi`, `Mombassa`)
- Missing values in weight, driver, weather, customer type, vehicle service date and some delivery times
- Impossible values: negative weights, absurd weights (up to 120,000 kg) and deliveries recorded before pickup
- Mixed date formats and delivery fees stored as text (for example `KES 1,200`)
- Duplicate shipment rows (about 1%) and duplicate customer rows
- Orphan delay incidents that point to shipments that do not exist
- Cancelled and in-transit shipments with no delivery time (legitimately missing)

## 8. Method

The notebook follows the structure in the AReL project brief:

| Section | What it covers |
|---|---|
| **A. Business Understanding** | Scenario, problem, objectives, analytical questions |
| **B. Data Understanding** | Loading, structure, data types, descriptive statistics, missing values, duplicates, inconsistencies |
| **C. Data Cleaning and Preparation** | Cleaning on `*_clean` copies (raw data is never overwritten), fixing types and labels, handling impossible values, building the analysis dataset with features such as driver experience and vehicle age |
| **D. Exploratory Data Analysis** | Trends, routes, service level, season and weather, vehicles and drivers, delay reasons, customer types, delay size and anomalies |
| **E. Data Visualization** | Line charts for trends, bar charts for comparisons, histograms for distributions, heatmaps for two-way patterns, each with an interpretation |
| **F. Insights and Recommendations** | Findings, business meaning, recommendations, limitations, next steps |

## 9. Repository structure

```
swifthaul-late-deliveries/
├── README.md
├── requirements.txt
├── data/
│   ├── customers.csv
│   ├── delay_incidents.csv
│   ├── drivers.csv
│   ├── routes.csv
│   ├── shipments.csv
│   └── vehicles.csv
├── notebooks/
│   └── logistics_late_delivery_analysis.ipynb
├── src/
│   └── generate_logistics_data.py
└── docs/
    ├── Reducing_Late_Deliveries_at_SwiftHaul_Logistics.pdf   # executive briefing
    └── AReL_Python_Portfolio_Project.pdf                     # project brief
```

The notebook reads its data from `../data`, so keep the `notebooks/` and `data/` folders side by side as shown.

## 10. How to reproduce

**Requirements:** Python 3.9+ with `pandas`, `numpy`, `matplotlib`, `seaborn` and `jupyter`.

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/swifthaul-late-deliveries.git
cd swifthaul-late-deliveries

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn jupyter

# 3. (Optional) Regenerate the synthetic data into ./data
python src/generate_logistics_data.py

# 4. Open the notebook and run all cells
jupyter notebook notebooks/logistics_late_delivery_analysis.ipynb
```

The generated CSVs are already included in `data/`. Step 3 is only needed if you want to rebuild them or change the `SEED` to produce a different but equally structured dataset.

## 11. Project deliverables

| AReL deliverable | Where to find it |
|---|---|
| Project proposal (industry, three problems, chosen problem) | Logistics & Supply Chain; chosen problem: late deliveries and SLA breaches |
| Dataset | [`data/`](data/) |
| Data generation documentation | [`src/generate_logistics_data.py`](src/generate_logistics_data.py) and Section 7 above |
| Python notebook | [`notebooks/logistics_late_delivery_analysis.ipynb`](notebooks/logistics_late_delivery_analysis.ipynb) |
| Visualizations | Section E of the notebook |
| Final report / project presentation | [`docs/Reducing_Late_Deliveries_at_SwiftHaul_Logistics.pdf`](docs/Reducing_Late_Deliveries_at_SwiftHaul_Logistics.pdf) |
| GitHub repository | This repository |

## 12. Tools

Python, pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook. AI assistance was used to design and generate the synthetic dataset and to support coding. I checked the generated data and can explain the analysis.

## 13. Author

**Mandela Chalingi Lotilo**
Monitoring, Evaluation and Learning (MEAL) professional and data analyst, Kakuma, Kenya
Certified Monitoring and Evaluation Professional (CMEP) | Diploma in M&E (Distinction)
Email: chalingimandela@gmail.com

Part of the AReL (Action for Refugee Life) Data Science & Machine Learning Programme.
