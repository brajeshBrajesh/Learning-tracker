import pandas as pd
import matplotlib.pyplot as plt
import os
import requests
from io import StringIO
import urllib3

# Suppress SSL warnings when verify=False
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

SHEET_ID = "1T8-bKvyo6Hv8P9HkW0hUG5y2NC-FajzVKLOzfGh14Es"

os.makedirs("docs/charts", exist_ok=True)

dsa_url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet=DSA_Tracker"
metro_url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet=Metro_Study_Log"

# Fetch CSV data using requests (handles SSL better)
dsa_response = requests.get(dsa_url, verify=False)
metro_response = requests.get(metro_url, verify=False)

dsa = pd.read_csv(StringIO(dsa_response.text))
metro = pd.read_csv(StringIO(metro_response.text))

dsa["Date"] = pd.to_datetime(dsa["Date"])
metro["Date"] = pd.to_datetime(metro["Date"])

# DSA Chart
daily_qns = dsa[dsa["Status"] == "Done"].groupby("Date").size()
plt.figure()
daily_qns.plot(kind="bar")
plt.title("DSA Questions Solved Per Day")
plt.tight_layout()
plt.savefig("docs/charts/dsa_daily.png")
plt.close()

# Metro Chart
daily_metro = metro.groupby("Date")["Duration(min)"].sum()
plt.figure()
daily_metro.plot(marker="o")
plt.title("Metro Study Time")
plt.grid(True)
plt.tight_layout()
plt.savefig("docs/charts/metro_time.png")
plt.close()
