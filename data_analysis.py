import pandas as pd
import plotly.express as px

# Load datasets
life = pd.read_csv("life_expectancy_by_country.csv")
air = pd.read_excel("aap_air_quality_database_2018_v14-(1).xlsx", header=2)

# This part renames columns for better readability and consistency. It also ensures that the key columns for merging (iso3, country_name, year) are correctly named in both datasets.

life = life.rename(columns={
    "country_code": "iso3",
    "country_name": "country_name",
    "year": "year",
    "value": "life_expectancy"
})

air = air.rename(columns={
    "Country": "country_name",
    "iso3": "iso3",
    "Year": "year",
    "Annual mean, ug/m3": "pm10",
    "Annual mean, ug/m3.1": "pm25"
})

#columns needed for analysis
life = life[["iso3", "country_name", "year", "life_expectancy"]]
air = air[["iso3", "country_name", "year", "pm10", "pm25", "Region"]]

# air pollution data cleaning: extract numeric values from pm10 and pm25 columns, which may contain non-numeric characters (e.g., "12.5 µg/m³"). This ensures that we can perform numerical analysis and plotting without errors.
air["pm25"] = air["pm25"].astype(str).str.extract(r"(\d+\.?\d*)")[0]
air["pm10"] = air["pm10"].astype(str).str.extract(r"(\d+\.?\d*)")[0]

air["pm25"] = pd.to_numeric(air["pm25"], errors="coerce")
air["pm10"] = pd.to_numeric(air["pm10"], errors="coerce")

# life expectancy for 2017 
target_year = 2017
life_y = life[life["year"] == target_year].copy()

# Using all years for better coverage in air quality data
air_y = air.copy()


# Aggregating air quality to country level

air_country = (
    air_y
    .groupby("iso3", as_index=False)
    .agg(
        avg_pm25=("pm25", "mean"),
        avg_pm10=("pm10", "mean"),
        region=("Region", "first")
    )
)

# Merging datasets 
merged = pd.merge(
    life_y,
    air_country,
    on="iso3",
    how="inner"
)

# Cleaning merged data.
plot_df = merged.dropna(subset=["life_expectancy", "avg_pm25"]).copy()

# Plot: Scatter plot with trendline to show relationship between PM2.5 and life expectancy. Each point represents a country, colored by region for additional insight. The trendline (OLS) helps visualize the overall association between air pollution and life expectancy.
fig = px.scatter(
    plot_df,
    x="avg_pm25",
    y="life_expectancy",
    hover_name="country_name",
    trendline="ols",
    labels={
        "avg_pm25": "Average PM2.5 (µg/m³)",
        "life_expectancy": "Life Expectancy (years)"
    },
    title="Higher Air Pollution is Associated with Lower Life Expectancy"
)

fig.update_traces(
    marker=dict(
        size=8,
        opacity=0.6,
        color="#4C78A8"
    )
)

fig.update_layout(
    template="simple_white",
    width=1000,
    height=650,
    title_x=0.5
)

fig.show()
# saves the plot as an HTML file
fig.write_html("pollution_vs_life_expectancy.html")
