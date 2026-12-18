"""
generate_logistics_data.py
==========================
AReL Python Portfolio Project - Logistics & Supply Chain
Business problem: Late deliveries and SLA breaches at a Kenyan courier & freight company

*** ALL DATA PRODUCED BY THIS SCRIPT IS SYNTHETIC. ***
The company "SwiftHaul Logistics Ltd" is fictional. The data does not describe
any real company or real performance.

Usage:
    pip install pandas numpy
    python generate_logistics_data.py

Output (CSV files in ./data):
    customers.csv, drivers.csv, vehicles.csv, routes.csv,
    shipments.csv, delay_incidents.csv

Reproducible: change SEED to get a different (but equally structured) dataset.
"""

import os
import numpy as np
import pandas as pd

# ----------------------------------------------------------------------------
# CONFIGURATION
# ----------------------------------------------------------------------------
SEED = 42
N_CUSTOMERS = 400
N_DRIVERS = 40
N_VEHICLES = 30
N_SHIPMENTS = 12000
START_DATE = pd.Timestamp("2024-01-01")
END_DATE = pd.Timestamp("2026-11-30")
OUT_DIR = "data"

rng = np.random.default_rng(SEED)
os.makedirs(OUT_DIR, exist_ok=True)

# ----------------------------------------------------------------------------
# 1. ROUTES  (origin, destination, distance_km, congestion_prone, frequency weight)
# ----------------------------------------------------------------------------
ROUTE_DEFS = [
    ("Nairobi", "Nairobi (Intra-city)", 18, 1, 22),
    ("Nairobi", "Thika", 45, 1, 9),
    ("Nairobi", "Machakos", 65, 0, 6),
    ("Nairobi", "Nakuru", 160, 1, 12),
    ("Nairobi", "Nyeri", 155, 0, 6),
    ("Nairobi", "Meru", 225, 0, 4),
    ("Nairobi", "Eldoret", 310, 0, 7),
    ("Nairobi", "Kisumu", 350, 1, 8),
    ("Nairobi", "Garissa", 370, 0, 2),
    ("Nairobi", "Kitale", 380, 0, 2),
    ("Nairobi", "Mombasa", 480, 1, 11),
    ("Nakuru", "Kisumu", 190, 0, 3),
    ("Mombasa", "Malindi", 120, 0, 2),
]
routes = pd.DataFrame(
    ROUTE_DEFS,
    columns=["origin_hub", "destination_town", "distance_km", "congestion_prone", "freq_w"],
)
routes.insert(0, "route_id", [f"R{str(i + 1).zfill(2)}" for i in range(len(routes))])
route_probs = routes["freq_w"] / routes["freq_w"].sum()

# ----------------------------------------------------------------------------
# 2. VEHICLES
# ----------------------------------------------------------------------------
VEHICLE_TYPES = {
    # type: (capacity_kg, avg_speed_kmh, share of fleet)
    "Motorbike": (30, 38, 0.17),
    "Van": (1000, 52, 0.43),
    "Light Truck": (3000, 48, 0.27),
    "Heavy Truck": (10000, 42, 0.13),
}
v_types = rng.choice(
    list(VEHICLE_TYPES), size=N_VEHICLES, p=[v[2] for v in VEHICLE_TYPES.values()]
)
vehicles = pd.DataFrame(
    {
        "vehicle_id": [f"V{str(i + 1).zfill(3)}" for i in range(N_VEHICLES)],
        "vehicle_type": v_types,
        "capacity_kg": [VEHICLE_TYPES[t][0] for t in v_types],
        "year_of_manufacture": rng.integers(2010, 2025, N_VEHICLES),
        "last_service_date": (
            pd.Timestamp("2026-11-30")
            - pd.to_timedelta(rng.integers(5, 220, N_VEHICLES), unit="D")
        ).strftime("%Y-%m-%d"),
        "fuel_type": rng.choice(["Diesel", "Petrol"], N_VEHICLES, p=[0.7, 0.3]),
    }
)
# make sure every vehicle type exists at least once
for vt in VEHICLE_TYPES:
    if vt not in vehicles["vehicle_type"].values:
        vehicles.loc[rng.integers(0, N_VEHICLES), "vehicle_type"] = vt
vehicles["capacity_kg"] = vehicles["vehicle_type"].map(lambda t: VEHICLE_TYPES[t][0])

# ----------------------------------------------------------------------------
# 3. DRIVERS
# ----------------------------------------------------------------------------
first = ["James", "Peter", "John", "Joseph", "David", "Samuel", "Daniel", "Paul", "Moses",
         "Hassan", "Ali", "Brian", "Kevin", "Dennis", "Collins", "Isaac", "Fredrick", "Erick",
         "Mary", "Grace", "Esther", "Lucy", "Faith", "Jane"]
last = ["Otieno", "Kamau", "Mwangi", "Njoroge", "Odhiambo", "Wanjiku", "Kiprop", "Kipchoge",
        "Mutua", "Musyoka", "Abdi", "Hussein", "Ochieng", "Maina", "Karanja", "Wafula",
        "Lokiru", "Ekai", "Barasa", "Cheruiyot"]
hire_dates = pd.Timestamp("2012-01-01") + pd.to_timedelta(
    rng.integers(0, (pd.Timestamp("2025-06-30") - pd.Timestamp("2012-01-01")).days, N_DRIVERS),
    unit="D",
)
drivers = pd.DataFrame(
    {
        "driver_id": [f"D{str(i + 1).zfill(3)}" for i in range(N_DRIVERS)],
        "driver_name": [f"{rng.choice(first)} {rng.choice(last)}" for _ in range(N_DRIVERS)],
        "hire_date": hire_dates.strftime("%Y-%m-%d"),
        "licence_class": rng.choice(["B", "C", "E"], N_DRIVERS, p=[0.35, 0.4, 0.25]),
        "employment_type": rng.choice(["Permanent", "Contract"], N_DRIVERS, p=[0.65, 0.35]),
    }
)
drivers["_hire_dt"] = hire_dates.values

# ----------------------------------------------------------------------------
# 4. CUSTOMERS
# ----------------------------------------------------------------------------
TOWNS = ["Nairobi", "Thika", "Machakos", "Nakuru", "Nyeri", "Meru", "Eldoret", "Kisumu",
         "Garissa", "Kitale", "Mombasa", "Malindi"]
town_p = np.array([40, 6, 4, 9, 4, 3, 6, 7, 1, 2, 16, 2], dtype=float)
town_p /= town_p.sum()
cust_type = rng.choice(["Corporate", "SME", "Individual"], N_CUSTOMERS, p=[0.22, 0.43, 0.35])
company_words = ["Savannah", "Rift", "Mara", "Kilimani", "Lakeside", "Highland", "Coastal",
                 "Baobab", "Acacia", "Jua Kali", "Pwani", "Tusker", "Umoja", "Harambee", "Zawadi"]
company_suffix = ["Traders", "Supplies", "Distributors", "Agencies", "Enterprises", "Retail Ltd",
                  "Pharma Ltd", "Foods Ltd", "Hardware", "Electronics"]
names = []
for t in cust_type:
    if t == "Individual":
        names.append(f"{rng.choice(first)} {rng.choice(last)}")
    else:
        names.append(f"{rng.choice(company_words)} {rng.choice(company_suffix)}")
customers = pd.DataFrame(
    {
        "customer_id": [f"C{str(i + 1).zfill(4)}" for i in range(N_CUSTOMERS)],
        "customer_name": names,
        "customer_type": cust_type,
        "town": rng.choice(TOWNS, N_CUSTOMERS, p=town_p),
        "signup_date": (
            pd.Timestamp("2020-01-01")
            + pd.to_timedelta(rng.integers(0, 365 * 5, N_CUSTOMERS), unit="D")
        ),
    }
)
customers["signup_date"] = customers["signup_date"].clip(upper=pd.Timestamp("2025-12-31"))
cust_weight = customers["customer_type"].map({"Corporate": 6.0, "SME": 2.0, "Individual": 0.6}).values
cust_weight = cust_weight * rng.lognormal(0, 0.6, N_CUSTOMERS)  # some customers ship far more

# ----------------------------------------------------------------------------
# 5. SHIPMENTS  (core table, with delay mechanics built in)
# ----------------------------------------------------------------------------
# 5a. pickup dates: seasonality (Nov-Dec peak, Jan low) and weekday pattern
all_days = pd.date_range(START_DATE, END_DATE, freq="D")
month_w = {1: 0.8, 2: 0.9, 3: 1.0, 4: 0.95, 5: 1.0, 6: 1.0, 7: 1.05, 8: 1.05, 9: 1.05,
           10: 1.1, 11: 1.35, 12: 1.5}
dow_w = {0: 1.1, 1: 1.0, 2: 1.0, 3: 1.0, 4: 1.2, 5: 0.7, 6: 0.15}  # Mon=0
day_w = np.array([month_w[d.month] * dow_w[d.dayofweek] for d in all_days])
day_w /= day_w.sum()
pickup_days = rng.choice(all_days, size=N_SHIPMENTS, p=day_w)
pickup_hours = rng.choice(np.arange(6, 19), size=N_SHIPMENTS,
                          p=(lambda a: a / a.sum())(np.array([3, 8, 10, 10, 9, 8, 7, 7, 8, 8, 6, 4, 2], dtype=float)))
pickup_dt = (pd.to_datetime(pickup_days) + pd.to_timedelta(pickup_hours, unit="h")
             + pd.to_timedelta(rng.integers(0, 60, N_SHIPMENTS), unit="m"))
order = np.argsort(pickup_dt.values)
pickup_dt = pickup_dt[order]

# 5b. route, weight, service level
route_idx = rng.choice(len(routes), size=N_SHIPMENTS, p=route_probs)
weight = np.clip(rng.lognormal(3.2, 1.35, N_SHIPMENTS), 0.5, 9000).round(1)
service_level = rng.choice(["Express", "Standard", "Economy"], N_SHIPMENTS, p=[0.22, 0.56, 0.22])
dist = routes["distance_km"].values[route_idx]
cong = routes["congestion_prone"].values[route_idx]

# 5c. vehicle choice based on weight and distance
veh_by_type = {t: vehicles.index[vehicles["vehicle_type"] == t].values for t in VEHICLE_TYPES}
veh_choice = np.empty(N_SHIPMENTS, dtype=int)
for i in range(N_SHIPMENTS):
    w, d = weight[i], dist[i]
    if w < 25 and d <= 70 and rng.random() < 0.6:
        t = "Motorbike"
    elif w < 800:
        t = "Van"
    elif w < 2800:
        t = "Light Truck"
    else:
        t = "Heavy Truck"
    veh_choice[i] = rng.choice(veh_by_type[t])

# 5d. driver and customer choice (eligibility: hired / signed up before pickup)
cust_signup = customers["signup_date"].values
hire_arr = drivers["_hire_dt"].values
driver_choice = np.empty(N_SHIPMENTS, dtype=int)
cust_choice = np.empty(N_SHIPMENTS, dtype=int)
for i in range(N_SHIPMENTS):
    p_time = pickup_dt[i].to_datetime64()
    elig_d = np.where(hire_arr <= p_time)[0]
    driver_choice[i] = rng.choice(elig_d)
    wts = cust_weight * (cust_signup <= p_time)
    cust_choice[i] = rng.choice(N_CUSTOMERS, p=wts / wts.sum())

# 5e. drivers' experience and vehicle age at pickup
exp_years = (pickup_dt.values - hire_arr[driver_choice]) / np.timedelta64(365, "D")
veh_year = vehicles["year_of_manufacture"].values[veh_choice]
veh_age = pickup_dt.year.values - veh_year
veh_type_arr = vehicles["vehicle_type"].values[veh_choice]
speed = np.array([VEHICLE_TYPES[t][1] for t in veh_type_arr], dtype=float)

# 5f. weather (rainy seasons: Mar-May, Oct-Dec)
months = pickup_dt.month.values
rain_p = np.where(np.isin(months, [3, 4, 5]), 0.35, np.where(np.isin(months, [10, 11, 12]), 0.30, 0.07))
is_rain = rng.random(N_SHIPMENTS) < rain_p
weather = np.where(is_rain, rng.choice(["Light Rain", "Heavy Rain"], N_SHIPMENTS, p=[0.65, 0.35]), "Clear")

# 5g. promised delivery time = pickup + handling + transit * buffer(service level)
buffer_map = {"Express": 1.12, "Standard": 1.30, "Economy": 1.55}
buf = np.array([buffer_map[s] for s in service_level])
transit_hours = dist / speed
handling_hours = np.where(np.array(service_level) == "Express", 0.5, 1.0)
promised_hours = handling_hours + transit_hours * buf
promised_dt = pickup_dt + pd.to_timedelta(np.ceil(promised_hours * 4) / 4, unit="h")

# 5h. delay mechanics (logistic model for whether a disruption occurs)
dow = pickup_dt.dayofweek.values
year_trend = np.select([pickup_dt.year.values == 2024, pickup_dt.year.values == 2025], [0.0, 0.15], 0.35)
logit = (
    -2.10
    + 0.85 * cong
    + 0.45 * np.isin(months, [11, 12])
    + 0.70 * (weather == "Heavy Rain") + 0.30 * (weather == "Light Rain")
    + 0.30 * (dow == 4) + 0.15 * (dow == 0)
    + 0.05 * np.clip(veh_age - 6, -6, 14)
    - 0.07 * np.clip(exp_years, 0, 10)
    + 0.45 * (veh_type_arr == "Heavy Truck") - 0.25 * (veh_type_arr == "Motorbike")
    + 0.35 * (np.array(service_level) == "Express")
    + 0.0004 * dist
    + year_trend
)
p_disrupt = 1 / (1 + np.exp(-logit))
disrupted = rng.random(N_SHIPMENTS) < p_disrupt
delay_hours = np.where(
    disrupted,
    np.maximum(0.5, rng.gamma(2.0, 2.2, N_SHIPMENTS) * (1 + dist / 600)),
    0.0,
)
actual_hours = handling_hours + transit_hours * rng.lognormal(0.0, 0.12, N_SHIPMENTS) + delay_hours
actual_dt = pickup_dt + pd.to_timedelta(np.round(actual_hours * 60), unit="m")

# 5i. status
status = np.array(["Delivered"] * N_SHIPMENTS, dtype=object)
status[rng.random(N_SHIPMENTS) < 0.025] = "Cancelled"
in_transit = pickup_dt >= (END_DATE - pd.Timedelta(days=2))
status[np.asarray(in_transit)] = "In Transit"

# 5j. money
fee_mult = np.select([np.array(service_level) == "Express", np.array(service_level) == "Economy"], [1.6, 0.8], 1.0)
delivery_fee = ((250 + 9.0 * dist + 0.06 * weight * dist / 10) * fee_mult * rng.normal(1, 0.06, N_SHIPMENTS)).round(0)
shipment_value = (weight * rng.lognormal(7.0, 0.7, N_SHIPMENTS)).round(0)

shipments = pd.DataFrame(
    {
        "shipment_id": [f"SH{str(i + 1).zfill(6)}" for i in range(N_SHIPMENTS)],
        "customer_id": customers["customer_id"].values[cust_choice],
        "route_id": routes["route_id"].values[route_idx],
        "vehicle_id": vehicles["vehicle_id"].values[veh_choice],
        "driver_id": drivers["driver_id"].values[driver_choice],
        "service_level": service_level,
        "weight_kg": weight,
        "shipment_value_kes": shipment_value,
        "delivery_fee_kes": delivery_fee,
        "weather_condition": weather,
        "pickup_datetime": pickup_dt,
        "promised_delivery_datetime": promised_dt,
        "actual_delivery_datetime": actual_dt,
        "status": status,
    }
)
# non-delivered shipments have no actual delivery time (legitimate missing values)
shipments.loc[shipments["status"].isin(["Cancelled", "In Transit"]), "actual_delivery_datetime"] = pd.NaT

# ----------------------------------------------------------------------------
# 6. DELAY INCIDENTS  (logged for ~92% of shipments that experienced a disruption)
# ----------------------------------------------------------------------------
REASONS = ["Traffic congestion", "Vehicle breakdown", "Bad weather", "Loading delay at depot",
           "Road closure / accident", "Customer unavailable", "Driver shortage"]
inc_rows = []
for i in np.where(disrupted & (status == "Delivered"))[0]:
    if rng.random() > 0.92:
        continue
    w = np.array([1.0, 0.8, 0.5, 0.7, 0.4, 0.5, 0.3])
    if cong[i]:
        w[0] += 2.5
    if weather[i] != "Clear":
        w[2] += 2.5 if weather[i] == "Heavy Rain" else 1.2
        w[4] += 0.6
    if veh_age[i] > 10:
        w[1] += 2.0
    if veh_type_arr[i] == "Heavy Truck":
        w[3] += 0.8
    reason = rng.choice(REASONS, p=w / w.sum())
    inc_rows.append(
        {
            "shipment_id": shipments.at[i, "shipment_id"],
            "delay_reason": reason,
            "reported_by": rng.choice(["Driver", "Dispatcher", "Customer"], p=[0.5, 0.35, 0.15]),
            "delay_hours_reported": round(float(delay_hours[i] * rng.normal(1, 0.1)), 1),
        }
    )
incidents = pd.DataFrame(inc_rows)
incidents.insert(0, "incident_id", [f"INC{str(i + 1).zfill(5)}" for i in range(len(incidents))])

# ----------------------------------------------------------------------------
# 7. INJECT REALISTIC DATA QUALITY ISSUES (for the cleaning step)
# ----------------------------------------------------------------------------
n = len(shipments)

# 7a. messy status labels
mess = rng.random(n) < 0.04
shipments.loc[mess, "status"] = shipments.loc[mess, "status"].map(
    lambda s: rng.choice([s.lower(), s.upper(), " " + s + " "])
)

# 7b. missing values
shipments.loc[rng.random(n) < 0.03, "weight_kg"] = np.nan
shipments.loc[rng.random(n) < 0.015, "driver_id"] = np.nan
shipments.loc[(shipments["status"].str.strip().str.lower() == "delivered") & (rng.random(n) < 0.02),
              "actual_delivery_datetime"] = pd.NaT
shipments.loc[rng.random(n) < 0.02, "weather_condition"] = np.nan

# 7c. impossible values: negative weights, absurd outliers, delivery before pickup
bad_w = rng.choice(n, 12, replace=False)
shipments.loc[bad_w[:6], "weight_kg"] = -shipments.loc[bad_w[:6], "weight_kg"].abs()
shipments.loc[bad_w[6:], "weight_kg"] = rng.choice([99999.0, 55000.0, 120000.0], 6)
bad_t = rng.choice(n, 10, replace=False)
shipments.loc[bad_t, "actual_delivery_datetime"] = shipments.loc[bad_t, "pickup_datetime"] - pd.to_timedelta(
    rng.integers(1, 30, 10), unit="h")

# 7d. mixed date formats and fee stored as text (convert datetimes to strings first)
for col in ["pickup_datetime", "promised_delivery_datetime", "actual_delivery_datetime"]:
    shipments[col] = shipments[col].dt.strftime("%Y-%m-%d %H:%M")
alt = rng.random(n) < 0.02
shipments.loc[alt, "pickup_datetime"] = pd.to_datetime(
    shipments.loc[alt, "pickup_datetime"]).dt.strftime("%d/%m/%Y %H:%M")
shipments["delivery_fee_kes"] = shipments["delivery_fee_kes"].astype("object")
txt_fee = rng.random(n) < 0.015
shipments.loc[txt_fee, "delivery_fee_kes"] = shipments.loc[txt_fee, "delivery_fee_kes"].map(lambda v: f"KES {int(v):,}")

# 7e. duplicate shipment rows (~1%)
dups = shipments.sample(frac=0.01, random_state=SEED)
shipments = pd.concat([shipments, dups], ignore_index=True).sample(frac=1, random_state=SEED + 1).reset_index(drop=True)

# 7f. customers: inconsistent town spelling/casing, missing type, duplicate rows
def mess_town(t):
    r = rng.random()
    if r < 0.04:
        return t.lower()
    if r < 0.07:
        return t.upper()
    if r < 0.09:
        return " " + t + " "
    if r < 0.10 and t == "Nairobi":
        return "Nbi"
    if r < 0.11 and t == "Mombasa":
        return "Mombassa"
    return t
customers["town"] = customers["town"].map(mess_town)
customers.loc[rng.random(N_CUSTOMERS) < 0.03, "customer_type"] = np.nan
customers["signup_date"] = customers["signup_date"].dt.strftime("%Y-%m-%d")
customers = pd.concat([customers, customers.sample(4, random_state=SEED)], ignore_index=True)

# 7g. vehicles: some missing service dates
vehicles.loc[rng.random(N_VEHICLES) < 0.07, "last_service_date"] = np.nan

# 7h. incidents: a few orphan records referencing unknown shipments
orph = pd.DataFrame(
    {
        "incident_id": [f"INC{str(len(incidents) + i + 1).zfill(5)}" for i in range(5)],
        "shipment_id": [f"SH9{str(i).zfill(5)}" for i in range(5)],
        "delay_reason": rng.choice(REASONS, 5),
        "reported_by": "Dispatcher",
        "delay_hours_reported": rng.uniform(1, 6, 5).round(1),
    }
)
incidents = pd.concat([incidents, orph], ignore_index=True)

# ----------------------------------------------------------------------------
# 8. SAVE
# ----------------------------------------------------------------------------
drivers = drivers.drop(columns=["_hire_dt"])
routes = routes.drop(columns=["freq_w"])
tables = {
    "customers": customers, "drivers": drivers, "vehicles": vehicles,
    "routes": routes, "shipments": shipments, "delay_incidents": incidents,
}
for name, df in tables.items():
    df.to_csv(os.path.join(OUT_DIR, f"{name}.csv"), index=False)
    print(f"{name:16s} {df.shape[0]:>6,} rows x {df.shape[1]:>2} cols")

# quick sanity check (for you to compare with your own analysis later)
chk = shipments.copy()
chk["status"] = chk["status"].str.strip().str.lower()
chk = chk[chk["status"] == "delivered"].drop_duplicates("shipment_id")
late = pd.to_datetime(chk["actual_delivery_datetime"], errors="coerce") > pd.to_datetime(
    chk["promised_delivery_datetime"], errors="coerce")
print(f"\nSanity check - approx late-delivery rate: {late.mean():.1%}")
print("Dataset is SYNTHETIC. Written to ./%s/" % OUT_DIR)
