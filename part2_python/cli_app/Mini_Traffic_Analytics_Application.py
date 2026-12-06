#!/usr/bin/env python
# coding: utf-8

# In[163]:


import logging
from pathlib import Path
import numpy as np
import pandas as pd
logging.basicConfig(
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("cli_app.log", encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True,
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# In[164]:


#load data
global df_data
try:
    df_data= pd.read_csv('Metro_Interstate_Traffic_Volume_added_feature.csv')
except (FileNotFoundError):
    logger.error('Cannot find the raw data file under the same directory. Please check')
else:
    num_rows = df_data.shape[0]
    num_cols = df_data.shape[1]
    logger.info('File loaded successfully. It contains %s rows and %s columns.', num_rows, num_cols)


# In[165]:


# display menu and get choice
def menu():
    print("\nMENU")
    print("A. Query traffic for a specific datetime")
    print("B. Identify high-traffic period")
    print("C. Compare weekday and weekend traffic")
    print("Q. Quit application")
    choice = input("SELECT CHOICE (Upper or Lower Letter): ")
    print("\n")
    return choice


# In[166]:


def queryTrafficOfDatetime():

    done = False
    while not done:
        try:
            DateTime   = input("Enter DateTime as required format yyyy-mm-dd hh:00:00 (ex. 2012-10-02 09:00:00): ")
            logger.info('User inputted DateTime %s', DateTime)
            traffic_of_datetime = df_data.loc[df_data["date_time"] == DateTime, "traffic_volume"].iloc[0]
            done     = True
        except (IndexError):
            logger.error('IndexError: DateTime entered is not found, possibly due to empty input, malformed datetime, or missing record in raw data')
        else:
            print(f'The traffic volume within 1h since {DateTime} is {traffic_of_datetime}')


# In[167]:


def indentifyHighTrafficPeriods():

    hourly_avg = df_data.groupby("hour")["traffic_volume"].mean().reset_index()
    hour_traffic_descending = hourly_avg.groupby("hour")["traffic_volume"].mean().sort_values(ascending=False).to_dict()

    done = False
    while not done:
        try:
            top_N_hour   = int(input("Enter the number of top traffic hours (integer between 1~24): "))
            if top_N_hour < 1 or top_N_hour > 24:
                raise ValueError("The number of hours is not between 1 and 24")
            done     = True
        except (ValueError) as e:
            logger.error('ValueError: %s',e)
        else:
            logger.info('User requested to see top %s hours traffic', top_N_hour)
            print(f"Top {top_N_hour} traffic hours and corresponding average traffic volumes are as below:")
            for key, value in list(hour_traffic_descending.items())[:top_N_hour]:
                print(f"Hour {key}: {value:.2f}")


# In[168]:


def compareDaytypeTraffic():

    daytype_avg = df_data.groupby("is_weekend_int")["traffic_volume"].mean().to_dict()
    daytype_dict = {
        0: "Weekday",
        1: "Weekend"
    }
    print("Weekday and weekend average traffic volumes are as below:")
    for key, value in list(daytype_avg.items()):
        print(f"{daytype_dict[key]}: {value:.2f}")


# In[169]:


# main

# despatch user's choice
selected = "X"
while selected != 'Q' and selected !='q':
    if   selected == 'A' or selected =='a':
        logger.info('Command A has been invoked')
        queryTrafficOfDatetime()
    elif selected == 'B' or selected =='b':
        logger.info('Command B has been invoked')
        indentifyHighTrafficPeriods()
    elif selected == 'C' or selected =='c':
        logger.info('Command C has been invoked')
        compareDaytypeTraffic()
    else: pass

    selected = menu()
    logger.info('User entered %s', selected)

logger.info('Quit application')

