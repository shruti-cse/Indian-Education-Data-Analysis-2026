from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
CHARTS = ROOT / "charts"
CHARTS.mkdir(exist_ok=True)

official = DATA / "education_data.csv"
demo = DATA / "education_data_demo.csv"
file_to_load = official if official.exists() else demo
df = pd.read_csv(file_to_load)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)
df = df.drop_duplicates()

numeric = ["year", "schools", "enrolment", "teachers", "dropout_rate", "electricity", "toilets", "computers", "drinking_water"]
for column in numeric:
    if column in df.columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

print("Loaded:", file_to_load)
print(df.head())
print(df.info())
print(df.describe())

sns.set_theme(style="whitegrid")
top = df.groupby("state", as_index=False)["enrolment"].sum().sort_values("enrolment", ascending=False).head(10)
plt.figure(figsize=(11, 6))
sns.barplot(data=top, x="enrolment", y="state", color="#3683B8")
plt.title("Top States by Student Enrolment")
plt.xlabel("Total enrolment")
plt.ylabel("State")
plt.tight_layout()
plt.savefig(CHARTS / "enrolment_by_state.png", dpi=150)
plt.close()

dropout = df.sort_values("dropout_rate", ascending=False).head(10)
plt.figure(figsize=(11, 6))
sns.barplot(data=dropout, x="dropout_rate", y="state", color="#D35852")
plt.title("States with Highest Dropout Rate")
plt.xlabel("Dropout rate (%)")
plt.ylabel("State")
plt.tight_layout()
plt.savefig(CHARTS / "dropout_by_state.png", dpi=150)
plt.close()

facility = df[["electricity", "toilets", "computers", "drinking_water"]].sum().sort_values(ascending=False)
facility.plot(kind="bar", color="#4C966C", figsize=(10, 6), title="School Infrastructure Availability")
plt.ylabel("Number of schools")
plt.tight_layout()
plt.savefig(CHARTS / "infrastructure.png", dpi=150)
plt.close()
