# EV Charging Infrastructure & Demand Corridor Analytics

A data analytics project examining India's national EV charging station distribution, urban demand corridors, and optimal hub placement using zonal K-Means clustering and interactive geospatial mapping.

## Key Highlights
- Cleaned national EV charging station and IEEE feeder datasets to model urban and highway demand corridors.
- Applied zonal K-Means clustering to identify **80 optimal charging hub coordinates** (`optimal_hub_coordinates.csv`).
- Analyzed Hyderabad EV consumption trends for 2024 (`hyderabad_consumption_master.csv`).
- Generated an interactive Folium network map (`india_ev_final_network.html`).

## Project Files
- `main_pipeline.py` — Core clustering, hub optimization, and Folium map generation pipeline
- `compile_hyderabad.py` — Compiles and cleans Hyderabad EV consumption data
- `plot_hyderabad_trends.py` — Generates trend visualizations for Hyderabad consumption
- `Indian_EV_Stations_Simplified.csv` / `ev_final.xlsx` — Cleaned EV station datasets
- `optimal_hub_coordinates.csv` — Output coordinates for 80 optimal charging hubs
- `india_ev_final_network.html` — Interactive Folium map of stations and proposed hubs

## Visualizations

### Optimal EV Hub Clusters Across India
![EV Clusters India](ev_clusters_india.png)

### Catchment Analysis
![EV Clusters Catchment](ev_clusters_catchment.png)

### Hyderabad EV Consumption (2024)
![Hyderabad EV Consumption 2024](hyderabad_ev_consumption_2024.png)

## How to Run
```bash
pip install pandas scikit-learn folium matplotlib openpyxl
python main_pipeline.py
python compile_hyderabad.py
python plot_hyderabad_trends.py
