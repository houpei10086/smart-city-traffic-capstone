#!/usr/bin/env python
# coding: utf-8

# In[92]:


import logging
import os
import numpy as np
import pandas as pd
logger = logging.getLogger(__name__)
logging.basicConfig(filename='pipeline.log', format='%(levelname)s:%(message)s', encoding='utf-8', level=logging.DEBUG)


# Instruction: Make sure the raw data file "Metro_Interstate_Traffic_Volume.csv" is under the same directory as this script

# **Part1: Load the csv file**

# In[93]:


try:
    df_data= pd.read_csv('Metro_Interstate_Traffic_Volume.csv')
except (FileNotFoundError):
    logger.error('Cannot find the raw data file under the same directory. Please check', exc_info=True)
else:
    num_rows = df_data.shape[0]
    num_cols = df_data.shape[1]
    logger.info('File loaded successfully. It contains %s rows and %s columns', num_rows, num_cols)


# **Part2: Validate the data schema**

# In[94]:


logger.info("DataFrame schema: %s", df_data.dtypes.to_dict())


# **Part3: Clean the data**

# In[95]:


#Standardise inconsistent categorical values
df_before = df_data.copy()

df_data["weather_description"] = df_data["weather_description"].str.lower()
df_data["holiday"] = df_data["holiday"].fillna("Not Holiday")

changed_mask = df_data.ne(df_before) & ~(df_data.isna() & df_before.isna())
rows_changed = changed_mask.any(axis=1).sum()

if rows_changed != 0:
    logger.warning("Total %s rows has been changed due to standardizing categorical values", rows_changed)
else:
    logger.info("No row has been changed")


# In[96]:


#Parse and validate date/time fields
df_before = df_data.copy()
df_data["date_time"] = pd.to_datetime(df_data["date_time"])
df_data["year"] = df_data["date_time"].dt.year
df_data["month"] = df_data["date_time"].dt.month
df_data["year_month_str"] = df_data["date_time"].dt.strftime("%Y-%m")

logger.warning("date_time field dtype has been changed from %s to %s. Columns \"year\", \"month\", \"year_month_str\" added", df_before["date_time"].dtype, df_data["date_time"].dtype)


# In[97]:


#Identify and remove duplicate rows
df_before = df_data.copy()
df_data = df_data.drop_duplicates()

changed_mask = df_data.ne(df_before) & ~(df_data.isna() & df_before.isna())
rows_changed = changed_mask.any(axis=1).sum()

if rows_changed != 0:
    logger.warning("Total %s duplicate rows has been removed", rows_changed)
else:
    logger.info("No row has been changed")


# In[98]:


#Detect and handle outliers or impossible values
df_before = df_data.copy()

#impute temp 0K
temp_mask = df_data["temp"]>200
df_data["temp"] = df_data["temp"].where(temp_mask, np.nan)

temp_group_medians = df_data.groupby("year_month_str")["temp"].transform("median")
df_data["temp"] = df_data["temp"].fillna(temp_group_medians)

#impute rain > 9K
rain_1h_mask = df_data["rain_1h"]<100
df_data["rain_1h"] = df_data["rain_1h"].where(rain_1h_mask, np.nan)

rain_1h_group_medians = df_data.groupby("year_month_str")["rain_1h"].transform("median")
df_data["rain_1h"] = df_data["rain_1h"].fillna(rain_1h_group_medians)

changed_mask = df_data.ne(df_before) & ~(df_data.isna() & df_before.isna())
rows_changed = changed_mask.any(axis=1).sum()

if rows_changed != 0:
    logger.warning("Total %s rows has been changed due to imputing faulty outlier values", rows_changed)
else:
    logger.info("No row has been changed")


# In[100]:


#Save data to csv
df_data.to_csv("Metro_Interstate_Traffic_Volume_cleaned.csv", index=False)

logger.info("Exported %d rows and %d columns", *df_data.shape)

