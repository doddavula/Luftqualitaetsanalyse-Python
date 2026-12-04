

import pandas as pd
import plotly.express as px

# Load cleaned data
df = pd.read_csv("data/cleaned_measurements.csv")

# Calculate average value per pollutant
avg_pollutants = (
    df.groupby("parameter", as_index=False)["value"]
    .mean()
)

# Create bar chart
fig = px.bar(
    avg_pollutants,
    x="parameter",
    y="value",
    title="Average Air Pollutant Measurements in Germany",
    labels={
        "parameter": "Pollutant",
        "value": "Average Value (µg/m³)"
    },
    text_auto=".2f"
)

fig.show()

# Create separate time-series charts for each pollutant

fig2 = px.line(
    df.sort_values("date"),
    x="date",
    y="value",
    facet_col="parameter",
    facet_col_wrap=2,
    title="Air Pollution Trends by Pollutant",
    labels={
        "date": "Date",
        "value": "Measurement (µg/m³)",
        "parameter": "Pollutant"
    },
    markers=True
)

# Give every pollutant its own Y-axis scale
fig2.update_yaxes(matches=None)

# Improve layout
fig2.update_layout(
    height=1200,
    showlegend=False
)

fig2.show()


