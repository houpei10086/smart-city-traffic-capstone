## Part 2 Python

This part of the project performs data cleaning, feature extraction, traffic pattern visualization and creation of a Mini Traffic Analytics Application.

Project sctructure:

```text
part2_python/
├── cli_app/
│   ├── Metro_Interstate_Traffic_Volume_added_feature.csv          # dataset generated after task 2
│   ├── Mini_Traffic_Analytics_Application.ipynb          # main script of cli app to run
│   ├── Mini_Traffic_Analytics_Application.py          # .py file of cli app
│   └── cli_app.log          # logging file for cli_app
├── figures/
│   ├── daytype_traffic_volume.png        # Generated visualization charts
│   ├── hourly_traffic_volume.png
│   └── traffic_volume_by_weather.png
├── pipeline.ipynb              # main script of task 1 to run
├── pipeline.py              # .py file of task 1
├── pipeline.log              # logging file for task 1
├── feature_engineering.ipynb              # main script of task 2 to run
├── feature_engineering.py              # .py file of task 2
├── feature_engineering.log              # logging file for task 2
├── visualizations.ipynb              # main script of task 3 to run
├── visualizations.py              # .py file of task 3
├── visualizations.log              # logging file for task 3
├── Interpretations on visualizations.docx              # interpretations on part 3 visualizations
├── Metro_Interstate_Traffic_Volume.csv              # raw data
├── Metro_Interstate_Traffic_Volume_cleaned.csv              # dataset generated after task 1
├── Metro_Interstate_Traffic_Volume_added_feature.csv              # dataset generated after task 2
├── Part 2 short summary.docx              # Methodology and Findings of part2
└── README.md                     # Project documentation
```

**logging configuration:**  
task 1 log is written in pipeline.log  
task 2 log is written in feature_engineering.log  
task 3 log is written in visualizations.log  
task 4 log is written in cli_app.log  

**logging level Reference:**  
DEBUG: Detailed information, typically of interest only when diagnosing problems.  
INFO: Confirmation that things are working as expected.  
WARNING: An indication that something unexpected happened, or indicative of some problem in the near future (e.g. ‘disk space low’). The software is still working as expected.  
ERROR: Due to a more serious problem, the software has not been able to perform some function.  
CRITICAL: A serious error, indicating that the program itself may be unable to continue running.  

### How to run the project  
This project is only designed to run in Jupyter Notebook. Do not run it in Google Colab.  

**Task1**  
Ensure your raw data file "Metro_Interstate_Traffic_Volume.csv" and "pipeline.ipynb" notebook file are placed inside the 'part2_python/' directory, then execute pipeline.ipynb in Jupyter Notebook. After that, a new file "Metro_Interstate_Traffic_Volume_cleaned.csv" will be generated. This is the dataset output after task1. log is written in "pipeline.log"  

**Task2**  
Execute feature_engineering.ipynb in Jupyter Notebook. After that, a new file "Metro_Interstate_Traffic_Volume_added_feature.csv" will be generated. This is the dataset output after task2. log is written in "feature_engineering.log"  

**Task3**  
Execute visualizations.ipynb in Jupyter Notebook. Plot images will be saved under "part2_python/figures/". log is written in visualizations.log  

**Task4**  
Copy the dataset file "Metro_Interstate_Traffic_Volume_added_feature.csv" into "part2_python/cli_app/" folder. Run "Mini_Traffic_Analytics_Application.ipynb" in Jupyter Notebook. log is written in cli_app.log
