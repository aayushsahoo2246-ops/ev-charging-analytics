import os
import re
import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc

app = Dash(__name__, external_stylesheets=[dbc.themes.CYBORG, dbc.icons.BOOTSTRAP], suppress_callback_exceptions=True)
server = app.server

BG_BLACK = "#000000"
SURFACE = "#0B0B0B"
SURFACE_BORDER = "rgba(255,255,255,0.07)"
TEXT_PRIMARY = "#EDEDED"
TEXT_MUTED = "#8A8A8E"
ACCENT_GOLD = "#C9A24B"
ACCENT_TEAL = "#3FA796"

df = pd.read_csv("hyderabad_consumption_master.csv")

def extract_month(filename):
    filename = str(filename)
    months = {
        "jan": "Jan", "feb": "Feb", "mar": "Mar", "apr": "Apr",
        "may": "May", "jun": "Jun", "jul": "Jul", "aug": "Aug",
        "sep": "Sep", "oct": "Oct", "nov": "Nov", "dec": "Dec"
    }
    for key, val in months.items():
        if re.search(key, filename, re.IGNORECASE):
            return val
    return None

df["Month"] = df["source_file"].apply(extract_month)
monthly_summary = df.groupby("Month", as_index=False)["units"].sum()

month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
monthly_summary["Month"] = pd.Categorical(monthly_summary["Month"], categories=month_order, ordered=True)
monthly_summary = monthly_summary.sort_values("Month").dropna(subset=["Month"])

total_units_consumed = monthly_summary["units"].sum()

fig_hyderabad = px.bar(
    monthly_summary, x="Month", y="units",
    labels={"Month": "", "units": "Energy (kWh)"},
    text_auto=".2s",
    color="units",
    color_continuous_scale=["#3A2E17", "#C9A24B", "#F1D998"],
)
fig_hyderabad.update_traces(
    textfont_size=12,
    textfont_color=TEXT_MUTED,
    textangle=0,
    textposition="outside",
    cliponaxis=False,
    marker_line_width=0,
)
fig_hyderabad.update_layout(
    template="plotly_dark",
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color=TEXT_MUTED, size=12),
    margin=dict(l=10, r=10, t=10, b=10),
    showlegend=False,
    coloraxis_showscale=False,
    xaxis=dict(showgrid=False, linecolor=SURFACE_BORDER, tickfont=dict(color=TEXT_MUTED)),
    yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.04)", zeroline=False),
    bargap=0.35,
)

def load_map(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "<h3 style='color:#8A8A8E;font-family:Inter,sans-serif;padding:24px;'>Map not found. Please run the ML pipeline first.</h3>"

map_step1 = load_map("india_ev_step1_real.html")
map_step2 = load_map("india_ev_step2_forecast.html")
map_step3 = load_map("india_ev_final_network.html")

app.index_string = """
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;500;600;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@500;600&display=swap" rel="stylesheet">
        <style>
            html, body { background-color: #000000 !important; }
            body { font-family: 'Inter', sans-serif; color: #EDEDED; }

            .brand-title {
                font-family: 'Sora', sans-serif;
                letter-spacing: 0.5px;
            }

            .eyebrow {
                font-family: 'Inter', sans-serif;
                font-size: 11px;
                font-weight: 600;
                letter-spacing: 1.8px;
                text-transform: uppercase;
                color: #8A8A8E;
            }

            .section-heading {
                font-family: 'Sora', sans-serif;
                font-weight: 600;
                color: #EDEDED;
                letter-spacing: 0.2px;
            }

            .kpi-value {
                font-family: 'IBM Plex Mono', monospace;
                font-weight: 600;
                letter-spacing: 0.5px;
                color: #EDEDED;
            }

            .kpi-card {
                background: #0B0B0B;
                border: 1px solid rgba(255,255,255,0.07);
                border-top: 2px solid #C9A24B;
                border-radius: 10px;
                transition: transform 0.18s ease, border-color 0.18s ease, background 0.18s ease;
            }
            .kpi-card:hover {
                transform: translateY(-3px);
                border-color: rgba(201,162,75,0.45);
                background: #0F0F0F;
            }

            .icon-badge {
                width: 44px;
                height: 44px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                background: rgba(201,162,75,0.10);
                border: 1px solid rgba(201,162,75,0.25);
                color: #C9A24B;
                flex-shrink: 0;
            }

            .panel-card {
                background: #0B0B0B;
                border: 1px solid rgba(255,255,255,0.07);
                border-radius: 12px;
            }

            .panel-header {
                border-bottom: 1px solid rgba(255,255,255,0.06);
                background: transparent !important;
                padding: 20px 22px 16px 22px !important;
            }

            .app-navbar {
                background: #000000 !important;
                border-bottom: 1px solid rgba(201,162,75,0.18);
            }

            ::-webkit-scrollbar { width: 8px; height: 8px; }
            ::-webkit-scrollbar-track { background: #000000; }
            ::-webkit-scrollbar-thumb { background: #232323; border-radius: 8px; }
            ::-webkit-scrollbar-thumb:hover { background: #3a3a3a; }

            .footer-text {
                font-family: 'Inter', sans-serif;
                font-size: 12px;
                letter-spacing: 0.6px;
                color: #55555A;
            }
            
            .nav-tabs {
                border-bottom: 1px solid rgba(255,255,255,0.1) !important;
            }
            .nav-tabs .nav-link {
                color: #8A8A8E !important;
                background: transparent !important;
                border: none !important;
                border-bottom: 2px solid transparent !important;
                padding-bottom: 10px;
                font-family: 'Inter', sans-serif;
                font-size: 14px;
                font-weight: 500;
            }
            .nav-tabs .nav-link.active {
                color: #C9A24B !important;
                border-bottom: 2px solid #C9A24B !important;
            }
            .nav-tabs .nav-link:hover {
                color: #EDEDED !important;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
"""

navbar = dbc.Navbar(
    dbc.Container(
        html.Div(
            [
                html.I(className="bi bi-lightning-charge-fill me-2", style={"color": ACCENT_GOLD, "fontSize": "22px"}),
                html.Span("EV Analytics Command Center", className="brand-title", style={"fontSize": "20px", "fontWeight": "600", "color": TEXT_PRIMARY}),
            ],
            style={"display": "flex", "alignItems": "center", "padding": "14px 0"},
        ),
        fluid=True,
    ),
    className="app-navbar mb-5",
    dark=True,
    color=BG_BLACK,
)

def create_kpi_card(title, value, icon_class):
    return dbc.Card(
        dbc.CardBody(
            html.Div(
                [
                    html.Div(html.I(className=f"{icon_class}"), className="icon-badge"),
                    html.Div(
                        [
                            html.Div(value, className="kpi-value", style={"fontSize": "26px", "lineHeight": "1.1"}),
                            html.Div(title, className="eyebrow mt-1"),
                        ],
                        className="ms-3",
                    ),
                ],
                style={"display": "flex", "alignItems": "center"},
            ),
            className="p-4",
        ),
        className="kpi-card h-100",
    )

app.layout = html.Div(
    [
        navbar,
        dbc.Container(
            [
                dbc.Row(
                    [
                        dbc.Col(create_kpi_card("Total Energy Consumed · Hyderabad", f"{total_units_consumed:,.0f} kWh", "bi bi-lightning-charge-fill"), md=4, className="mb-3 mb-md-0"),
                        dbc.Col(create_kpi_card("National Strategic Hubs", "80 Locations", "bi bi-geo-alt-fill"), md=4, className="mb-3 mb-md-0"),
                        dbc.Col(create_kpi_card("Data Points Analyzed", "10,500+", "bi bi-bar-chart-fill"), md=4),
                    ],
                    className="mb-4 g-3",
                ),

                dbc.Row(
                    [
                        dbc.Col(
                            dbc.Card(
                                [
                                    dbc.CardHeader(
                                        [
                                            html.Div("AI-Generated", className="eyebrow mb-1"),
                                            html.H5("National Hub Optimization Demonstration", className="section-heading mb-1"),
                                            
                                            dbc.Tabs(
                                                [
                                                    dbc.Tab(label="1. Current Stations", tab_id="tab-1"),
                                                    dbc.Tab(label="2. Forecasted Demand", tab_id="tab-2"),
                                                    dbc.Tab(label="3. AI Optimized Hubs", tab_id="tab-3"),
                                                ],
                                                id="map-tabs",
                                                active_tab="tab-1",
                                                className="mt-3",
                                            )
                                        ],
                                        className="panel-header",
                                    ),
                                    dbc.CardBody(
                                        html.Iframe(
                                            id="map-iframe",
                                            srcDoc=map_step1,
                                            width="100%",
                                            height="500px",
                                            style={"border": "none", "borderRadius": "8px", "backgroundColor": "#ffffff"},
                                        ),
                                        className="p-3",
                                    ),
                                ],
                                className="panel-card h-100",
                            ),
                            lg=7,
                            className="mb-4 mb-lg-0",
                        ),

                        dbc.Col(
                            dbc.Card(
                                [
                                    dbc.CardHeader(
                                        [
                                            html.Div("2024 · Regional", className="eyebrow mb-1"),
                                            html.H5("Hyderabad Consumption Trends", className="section-heading mb-1"),
                                            html.P("Monthly energy draw from regional charging stations.", className="mb-0", style={"color": TEXT_MUTED, "fontSize": "13.5px"}),
                                        ],
                                        className="panel-header",
                                    ),
                                    dbc.CardBody(
                                        dcc.Graph(figure=fig_hyderabad, style={"height": "520px"}, config={"displayModeBar": False}),
                                        className="p-3",
                                    ),
                                ],
                                className="panel-card h-100",
                            ),
                            lg=5,
                        ),
                    ]
                ),

                dbc.Row(
                    dbc.Col(
                        html.P("DATA ANALYTICS PROJECT  ·  POWERED BY DASH & PLOTLY", className="footer-text text-center mt-5 mb-4"),
                    )
                ),
            ],
            fluid=True,
            className="px-4",
        ),
    ],
    style={"backgroundColor": BG_BLACK, "minHeight": "100vh"},
)

@app.callback(
    Output("map-iframe", "srcDoc"),
    Input("map-tabs", "active_tab")
)
def switch_map_tab(active_tab):
    if active_tab == "tab-1":
        return map_step1
    elif active_tab == "tab-2":
        return map_step2
    elif active_tab == "tab-3":
        return map_step3
    return map_step1

if __name__ == "__main__":
    app.run(debug=True)