# Pollution vs Life Expectancy Analysis

## Overview
This project explores the relationship between air pollution (PM2.5) and life expectancy across countries.

## Dataset
- Life expectancy dataset (country-level)
- WHO air quality dataset

## Method
- Cleaned non-numeric pollution values
- Aggregated air quality to country level
- Merged datasets using ISO3 country codes
- Visualized relationship using Plotly

## Key Insight
The visualization suggests that higher pollution levels are associated with lower life expectancy.

## How to Run

```bash
pip install -r requirements.txt
python data_analysis.py
