import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error

path = sys.argv[1] if len(sys.argv) > 1 else "datasets/uber.csv"
df = pd.read_csv(path)
df.columns = df.columns.str.strip().str.lower()

required = ["fare_amount", "pickup_longitude", "pickup_latitude",
            "dropoff_longitude", "dropoff_latitude", "passenger_count"]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

df = df[required + (["pickup_datetime"] if "pickup_datetime" in df.columns else [])].copy()
for c in required:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df = df.dropna()
df = df[(df.fare_amount > 0) & (df.passenger_count.between(1, 6))]
df = df[df.pickup_longitude.between(-180, 180) & df.dropoff_longitude.between(-180, 180)]
df = df[df.pickup_latitude.between(-90, 90) & df.dropoff_latitude.between(-90, 90)]

def haversine(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    return 6371 * 2 * np.arcsin(np.sqrt(a))

df["distance_km"] = haversine(df.pickup_latitude, df.pickup_longitude,
                              df.dropoff_latitude, df.dropoff_longitude)
df = df[df.distance_km.between(0.05, 100)]

features = ["distance_km", "passenger_count"]
if "pickup_datetime" in df.columns:
    dt = pd.to_datetime(df.pickup_datetime, errors="coerce")
    df["hour"], df["day"], df["month"] = dt.dt.hour, dt.dt.day, dt.dt.month
    df = df.dropna(subset=["hour", "day", "month"])
    features += ["hour", "day", "month"]

X, y = df[features], df["fare_amount"]
print("Correlation with fare:\n", df[features + ["fare_amount"]].corr()["fare_amount"])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
}
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(f"\n{name}")
    print("R2:", round(r2_score(y_test, pred), 4))
    print("RMSE:", round(np.sqrt(mean_squared_error(y_test, pred)), 4))
