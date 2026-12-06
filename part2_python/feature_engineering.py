#!/usr/bin/env python
# coding: utf-8

# In[66]:


import logging
import numpy as np
import pandas as pd
logging.basicConfig(
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("feature_engineering.log", encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True,
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# **Instruction: Make sure the raw data file "Metro_Interstate_Traffic_Volume_cleaned.csv" is under the same directory as this script**

# In[67]:


try:
    df_data= pd.read_csv('Metro_Interstate_Traffic_Volume_cleaned.csv')
except (FileNotFoundError):
    logger.error('Cannot find the raw data file under the same directory. Please check', exc_info=True)
else:
    num_rows = df_data.shape[0]
    num_cols = df_data.shape[1]
    logger.info('File loaded successfully. It contains %s rows and %s columns. This is before feature engineering', num_rows, num_cols)


# In[68]:


logger.info("DataFrame schema: %s", df_data.dtypes.to_dict())


# **Time Features**

# In[69]:


num_rows = df_data.shape[0]
num_cols = df_data.shape[1]
logger.info('Data contains %s rows and %s columns. This is before time feature creation', num_rows, num_cols)
df_data["date_time"] = pd.to_datetime(df_data["date_time"])

#hour
df_data["hour"] = df_data["date_time"].dt.hour

#cyclical encoding of hour
T1 = 24
df_data['hour_sin'] = np.sin(2 * np.pi * df_data['hour'] / T1)

#day of week
df_data["day_num"] = df_data["date_time"].dt.day_of_week
df_data["day_name"] = df_data["date_time"].dt.day_name()

#cyclical encoding of day of week
T2 = 7
df_data['day_num_sin'] = np.sin(2 * np.pi * df_data['day_num'] / T2)

#weekend indicator
df_data["is_weekend_int"] = (df_data["date_time"].dt.day_of_week >= 5).astype(int)

num_rows = df_data.shape[0]
num_cols = df_data.shape[1]
logger.info('Data contains %s rows and %s columns. This is after time feature creation', num_rows, num_cols)


# **Weather Features**

# In[70]:


#Encode relevant categorical weather variables
from sklearn.preprocessing import OneHotEncoder

num_rows = df_data.shape[0]
num_cols = df_data.shape[1]
logger.info('Data contains %s rows and %s columns. This is before weather feature creation', num_rows, num_cols)

encoder = OneHotEncoder(sparse_output=False, dtype=int, handle_unknown='ignore')
encoded_data = encoder.fit_transform(df_data[['weather_main']])

# Convert back to DataFrame with column names
encoded_df = pd.DataFrame(encoded_data, columns=encoder.get_feature_names_out(['weather_main']))

# Concat with main
df_data = pd.concat([df_data, encoded_df], axis=1)

# good weather indicator
df_data['good_weather'] = df_data['weather_main'].str.contains('Clear|Clouds', case=False, na=False).astype(int)

num_rows = df_data.shape[0]
num_cols = df_data.shape[1]
logger.info('Data contains %s rows and %s columns. This is after weather feature creation', num_rows, num_cols)


# **Numerical Features**

# In[71]:


#Create normalised/scaled versions of at least two continuous variables.

from sklearn.preprocessing import StandardScaler, RobustScaler

num_rows = df_data.shape[0]
num_cols = df_data.shape[1]
logger.info('Data contains %s rows and %s columns. This is before numerical feature creation', num_rows, num_cols)

#Z-score for temp
cols_to_scale = ['temp']
scaler = StandardScaler()

scaler.set_output(transform="pandas")
df_data["temp_normalized"] = scaler.fit_transform(df_data[cols_to_scale])

#Robust scaler for rain_1h and snow_1h
cols_to_scale = ['rain_1h', 'snow_1h']
scaler = RobustScaler()

scaler.set_output(transform="pandas")
scaled_df = scaler.fit_transform(df_data[cols_to_scale]).add_suffix('_scaled')
df_data = pd.concat([df_data, scaled_df], axis=1)

num_rows = df_data.shape[0]
num_cols = df_data.shape[1]
logger.info('Data contains %s rows and %s columns. This is after numerical feature creation', num_rows, num_cols)


# **Traffic Target**

# In[72]:


#Create a data-driven congestion category based on traffic volume
#Document the logic used to create their target/category

'''
traffic_volume column is used to calculate the quartiles as cutoff values for categorizing Congestion level.
traffic_volume < Q1 : Congestion is Low
Q1 <= traffic_volume < Median : Congestion is Medium_Low
Median <= traffic_volume < Q3 : Congestion is Medium_High
traffic_volume >= Q3 : Congestion is High
'''

num_rows = df_data.shape[0]
num_cols = df_data.shape[1]
logger.info('Data contains %s rows and %s columns. This is before Congestion feature creation', num_rows, num_cols)

df_data['Congestion'] = pd.qcut(
    df_data['traffic_volume'],
    q=4,
    labels=['Low', 'Medium_Low', 'Medium_High', 'High']
)

quartiles = df_data['traffic_volume'].quantile([0.25, 0.50, 0.75]).tolist()

logger.debug('traffic volume Q1, median and Q3 cutoff values are %s , %s and %s', quartiles[0], quartiles[1], quartiles[2])

num_rows = df_data.shape[0]
num_cols = df_data.shape[1]
logger.info('Data contains %s rows and %s columns. This is after Congestion feature creation', num_rows, num_cols)


# In[73]:


#Save data to csv
df_data.to_csv("Metro_Interstate_Traffic_Volume_added_feature.csv", index=False)

logger.info("Exported %d rows and %d columns", *df_data.shape)

