

from pathlib import Path

import pandas as pd
import plotly.express as px

from dash import Dash, dcc, html, Input, Output


# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "cleaned_measurements.csv"

df = pd.read_csv(DATA_FILE)

df["date"] = pd.to_datetime(
    df["date"], utc=True, errors="coerce"
)

df["value"] = pd.to_numeric(
    df["value"], errors="coerce"
)

df = df.dropna(
    subset=["date", "value", "location_name", "parameter"]
)

df["parameter"] = (
    df["parameter"].astype(str).str.lower().str.strip()
)

df["location_name"] = df["location_name"].astype(str)

# Create month column for filtering
df["month"] = df["date"].dt.strftime("%Y-%m")

# Available filter values
pollutants = sorted(df["parameter"].unique())
locations = sorted(df["location_name"].unique())

available_months = sorted(df["month"].unique())

month_options = [
    {
        "label": pd.to_datetime(month).strftime("%B %Y"),
        "value": month
    }
    for month in available_months
]

default_month = available_months[0]


# --------------------------------------------------
# 2. DASH APP
# --------------------------------------------------

app = Dash(__name__)
server = app.server
app.title = "Air Quality Analysis Dashboard"


# --------------------------------------------------
# 3. STYLES
# --------------------------------------------------

page_style = {
    "fontFamily": "Arial, sans-serif",
    "backgroundColor": "#f4f6f9",
    "minHeight": "100vh",
    "padding": "25px"
}

card_style = {
    "backgroundColor": "white",
    "padding": "20px",
    "borderRadius": "10px",
    "boxShadow": "0 2px 6px rgba(0,0,0,0.08)",
    "flex": "1",
    "textAlign": "center"
}

filter_style = {
    "backgroundColor": "white",
    "padding": "18px",
    "borderRadius": "10px",
    "flex": "1",
    "minWidth": "200px"
}

chart_style = {
    "backgroundColor": "white",
    "padding": "15px",
    "borderRadius": "10px",
    "marginTop": "20px"
}


def create_kpi(title, value, element_id):
    return html.Div(
        [
            html.H4(
                title,
                style={"color": "#555", "fontSize": "16px"}
            ),
            html.H2(
                value,
                id=element_id,
                style={"color": "#17365D"}
            )
        ],
        style=card_style
    )


# --------------------------------------------------
# 4. DASHBOARD LAYOUT
# --------------------------------------------------

app.layout = html.Div(
    [

        html.Div(
            [
                html.H1(
                    "Air Quality Analysis Dashboard",
                    style={
                        "color": "#17365D",
                        "textAlign": "center"
                    }
                ),

                html.P(
                    "Explore historical air quality measurements "
                    "across monitoring locations in Germany.",
                    style={
                        "textAlign": "center",
                        "color": "#666"
                    }
                )
            ]
        ),

        # FILTERS
        html.Div(
            [

                html.Div(
                    [
                        html.Label("Monitoring Location"),

                        dcc.Dropdown(
                            id="location-filter",
                            options=[
                                {"label": loc, "value": loc}
                                for loc in locations
                            ],
                            value=locations[0],
                            clearable=False
                        )
                    ],
                    style=filter_style
                ),

                html.Div(
                    [
                        html.Label("Pollutant"),

                        dcc.Dropdown(
                            id="pollutant-filter",
                            options=[
                                {"label": p.upper(), "value": p}
                                for p in pollutants
                            ],
                            value=pollutants[0],
                            clearable=False
                        )
                    ],
                    style=filter_style
                ),

                html.Div(
                    [
                        html.Label("Available Date Range"),

                        dcc.Dropdown(
                            id="month-filter",
                            options=month_options,
                            value=default_month,
                            clearable=False
                        )
                    ],
                    style=filter_style
                )

            ],
            style={
                "display": "flex",
                "gap": "15px",
                "flexWrap": "wrap",
                "marginTop": "25px"
            }
        ),

        # KPI CARDS
        html.Div(
            [

                create_kpi(
                    "Total Measurements",
                    "0",
                    "total-measurements"
                ),

                create_kpi(
                    "Average Measurement",
                    "0",
                    "average-measurement"
                ),

                create_kpi(
                    "Monitoring Locations",
                    "0",
                    "total-locations"
                )

            ],
            style={
                "display": "flex",
                "gap": "15px",
                "flexWrap": "wrap",
                "marginTop": "25px"
            }
        ),

        # TREND CHART
        html.Div(
            [
                dcc.Graph(
                    id="measurement-chart"
                )
            ],
            style=chart_style
        ),

        # POLLUTANT COMPARISON CHART
        html.Div(
            [
                dcc.Graph(
                    id="pollutant-comparison-chart"
                ),

                html.P(
                    "Note: Different pollutants have different "
                    "health effects and air-quality guideline limits. "
                    "Their average concentrations should not be "
                    "directly compared to assess health risks.",

                    style={
                        "fontSize": "13px",
                        "color": "#666",
                        "marginTop": "5px",
                        "padding": "0 10px"
                    }
                )
            ],
            style=chart_style
        ),

        # FOOTER
        html.P(
            "Data source: OpenAQ | Historical measurements",
            style={
                "textAlign": "center",
                "color": "#777",
                "marginTop": "25px",
                "fontSize": "13px"
            }
        )

    ],
    style=page_style
)


# --------------------------------------------------
# 5. UPDATE KPIs AND TREND CHART
# --------------------------------------------------

@app.callback(

    Output("total-measurements", "children"),
    Output("average-measurement", "children"),
    Output("total-locations", "children"),
    Output("measurement-chart", "figure"),

    Input("location-filter", "value"),
    Input("pollutant-filter", "value"),
    Input("month-filter", "value")

)

def update_dashboard(
    selected_location,
    selected_pollutant,
    selected_month
):

    matching_data = df[
        (df["parameter"] == selected_pollutant)
        & (df["month"] == selected_month)
    ]

    # Count all locations matching pollutant and month
    total_locations = matching_data[
        "location_name"
    ].nunique()

    # Filter by selected location
    filtered_df = matching_data[
        matching_data["location_name"] == selected_location
    ].sort_values("date")

    total_measurements = len(filtered_df)

    if total_measurements > 0:

        average_value = filtered_df["value"].mean()

        average_text = f"{average_value:.2f} µg/m³"

        fig = px.line(
            filtered_df,
            x="date",
            y="value",
            markers=True,
            title=(
                f"{selected_pollutant.upper()} Measurements "
                f"at {selected_location}"
            ),
            labels={
                "date": "Date",
                "value": "Measurement (µg/m³)"
            }
        )

    else:

        average_text = "No data"

        fig = px.line(
            title="No measurements available for this selection"
        )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Date",
        yaxis_title="Measurement (µg/m³)"
    )

    return (
        str(total_measurements),
        average_text,
        str(total_locations),
        fig
    )


# --------------------------------------------------
# 6. POLLUTANT COMPARISON CHART
# --------------------------------------------------

@app.callback(

    Output("pollutant-comparison-chart", "figure"),

    Input("month-filter", "value")

)

def update_pollutant_comparison(selected_month):

    comparison_df = df[
        df["month"] == selected_month
    ]

    if comparison_df.empty:
        return px.bar(
            title="No measurements available for this month"
        )

    average_by_pollutant = (
        comparison_df
        .groupby("parameter", as_index=False)["value"]
        .mean()
        .sort_values("value", ascending=False)
    )

    fig = px.bar(
        average_by_pollutant,
        x="parameter",
        y="value",
        title="Average Recorded Concentration by Pollutant",
        labels={
            "parameter": "Pollutant",
            "value": "Average Measurement (µg/m³)"
        },
        text_auto=".2f"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Pollutant",
        yaxis_title="Average Measurement (µg/m³)"
    )

    return fig


# --------------------------------------------------
# 7. RUN APPLICATION
# --------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)
