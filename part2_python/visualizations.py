#!/usr/bin/env python
# coding: utf-8

# In[30]:


import logging
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
logging.basicConfig(
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("visualizations.log", encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True,
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# **Instruction: Make sure the raw data file "Metro_Interstate_Traffic_Volume_added_feature.csv" is under the same directory as this script**

# In[31]:


try:
    df_data= pd.read_csv('Metro_Interstate_Traffic_Volume_added_feature.csv')
except (FileNotFoundError):
    logger.error('Cannot find the raw data file under the same directory. Please check', exc_info=True)
else:
    num_rows = df_data.shape[0]
    num_cols = df_data.shape[1]
    logger.info('File loaded successfully. It contains %s rows and %s columns.', num_rows, num_cols)


# In[32]:


logger.info("DataFrame schema: %s", df_data.dtypes.to_dict())


# In[33]:


#Traffic demand by hour

hourly_avg = df_data.groupby("hour")["traffic_volume"].mean().reset_index()

plt.figure(figsize=(11, 5))
plt.plot(hourly_avg['hour'], hourly_avg['traffic_volume'], marker="o", color="#1f77b4", linewidth=2.5)
plt.fill_between(hourly_avg['hour'], hourly_avg['traffic_volume'], color="#1f77b4", alpha=0.12)

plt.title("Average Hourly Traffic Volume", fontsize=14, fontweight="bold", pad=12)
plt.xlabel("Hour of Day", fontsize=11)
plt.ylabel("Average Traffic Volume", fontsize=11)

plt.tight_layout()

try:
    output_dir = Path("C:/Users/user/Documents/smart_city_traffic_capstone/part2_python/figures")  # e.g., Path("C:/Users/Name/Charts") or Path("./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / "hourly_traffic_volume.png"
except(SyntaxError):
    logger.error('syntax error, likely due to wrong directory format', exc_info=True)
else:
    plt.savefig(file_path, dpi=300, bbox_inches="tight")
    logger.info("hourly_traffic_volume.png file successfully saved to %s", output_dir)


# In[34]:


#Weekday vs. weekend traffic

daytype_avg = df_data.groupby("is_weekend_int")["traffic_volume"].mean().reset_index()

fig, ax = plt.subplots(figsize=(6.5, 5))
sns.barplot(
    data=daytype_avg,
    x="is_weekend_int",
    y="traffic_volume",
    hue="is_weekend_int",
    width=0.5,
    errorbar=None,   # Remove error bars for a clean look (use "sd" or "ci" if desired)
    legend=False,
    ax=ax
)

for container in ax.containers:
    ax.bar_label(container, fmt="{:,.0f}", padding=4, fontsize=11, fontweight="bold")

ax.set_title("Overall Average Traffic Volume: Weekday vs. Weekend", fontsize=13, fontweight="bold", pad=14)
ax.set_xlabel("Is Weekend?")
ax.set_ylabel("Average Traffic Volume", fontsize=11)
ax.set_ylim(0, daytype_avg.groupby("is_weekend_int")["traffic_volume"].mean().max() * 1.15)

plt.tight_layout()

try:
    output_dir = Path("C:/Users/user/Documents/smart_city_traffic_capstone/part2_python/figures")  # e.g., Path("C:/Users/Name/Charts") or Path("./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / "daytype_traffic_volume.png"
except(SyntaxError):
    logger.error('syntax error, likely due to wrong directory format', exc_info=True)
else:
    plt.savefig(file_path, dpi=300, bbox_inches="tight")
    logger.info("daytype_traffic_volume.png file successfully saved to %s", output_dir)


# In[35]:


#Traffic and weather relationships

weather_avg = df_data.groupby("weather_main")["traffic_volume"].mean().reset_index()

sorted_order = (
    weather_avg.groupby("weather_main")["traffic_volume"]
    .mean()
    .sort_values(ascending=False)
    .index.tolist()
)

fig, ax = plt.subplots(figsize=(10, 5))
sns.barplot(
    data=weather_avg,
    x="weather_main",
    y="traffic_volume",
    hue="weather_main",
    order=sorted_order,
    hue_order=sorted_order,
    width=0.5,
    errorbar=None,   # Remove error bars for a clean look (use "sd" or "ci" if desired)
    legend=False,
    ax=ax
)

for container in ax.containers:
    ax.bar_label(container, fmt="{:,.0f}", padding=4, fontsize=11, fontweight="bold")

ax.set_title("Overall Average Traffic Volume by Weather", fontsize=13, fontweight="bold", pad=14)
ax.set_xlabel("Weather")
ax.set_ylabel("Average Traffic Volume", fontsize=11)
ax.set_ylim(0, weather_avg.groupby("weather_main")["traffic_volume"].mean().max() * 1.15)

plt.tight_layout()

try:
    output_dir = Path("C:/Users/user/Documents/smart_city_traffic_capstone/part2_python/figures")  # e.g., Path("C:/Users/Name/Charts") or Path("./output")
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / "traffic_volume_by_weather.png"
except(SyntaxError):
    logger.error('syntax error, likely due to wrong directory format', exc_info=True)
else:
    plt.savefig(file_path, dpi=300, bbox_inches="tight")
    logger.info("traffic_volume_by_weather.png file successfully saved to %s", output_dir)

