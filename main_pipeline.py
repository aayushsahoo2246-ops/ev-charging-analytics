import os
import pandas as pd
import numpy as np
import folium
from sklearn.cluster import KMeans

df_excel = pd.read_excel("ev_final.xlsx", sheet_name="ev_locations")
df_excel.columns = df_excel.columns.str.strip().str.lower()
df_excel_clean = df_excel[['latitude', 'longitude']].dropna()

df_csv = pd.read_csv("Indian_EV_Stations_Simplified.csv")
df_csv.columns = df_csv.columns.str.strip().str.lower()
df_csv_clean = df_csv[['latitude', 'longitude']].dropna()

df_real = pd.concat([df_excel_clean, df_csv_clean], ignore_index=True)
df_real['latitude'] = pd.to_numeric(df_real['latitude'], errors='coerce')
df_real['longitude'] = pd.to_numeric(df_real['longitude'], errors='coerce')
df_real = df_real.dropna()
df_real = df_real[(df_real['latitude'].between(8.0, 37.0)) & (df_real['longitude'].between(68.0, 97.0))]

df_real['lat_r'] = df_real['latitude'].round(4)
df_real['lon_r'] = df_real['longitude'].round(4)
df_real = df_real.drop_duplicates(subset=['lat_r', 'lon_r']).drop(columns=['lat_r', 'lon_r'])

print(f"{len(df_real)}")

predictive_corridor_seeds = {
    "Delhi_NCR": [28.6139, 77.2090], "Jaipur": [26.9124, 75.7873], 
    "Jodhpur_Bikaner": [27.5000, 72.5000], "Udaipur_Kota": [24.8000, 74.5000],
    "Chandigarh_Amritsar": [31.0000, 75.5000], "Dehradun_Shimla": [30.5000, 77.5000],
    "Agra_Kanpur": [26.8000, 79.5000], "Lucknow_Bareilly": [27.5000, 80.5000],
    "Varanasi_Gorakhpur": [25.8000, 83.0000], "Patna_Gaya": [25.2000, 85.0000],
    "Mumbai_Pune": [18.8000, 73.2000], "Nashik_Aurangabad": [19.9000, 74.8000],
    "Ahmedabad_Surat": [22.0000, 72.8000], "Nagpur": [21.1458, 79.0882],
    "Bhopal_Indore": [23.0000, 76.5000], "Gwalior_Jhansi": [25.8000, 78.3000],
    "Raipur_Bhilai": [21.2514, 81.6296], "Kolkata_Asansol": [22.8000, 87.8000],
    "Bhubaneswar_Sambalpur": [20.5000, 84.8000], "Visakhapatnam_Vijayawada": [16.8000, 81.5000],
    "Hyderabad_Warangal": [17.4000, 78.8000], "Bengaluru_Mysuru": [12.8000, 77.0000],
    "Chennai_Coimbatore": [11.8000, 78.5000], "Kerala_Corridor": [9.8000, 76.5000],
    "Guwahati_NE": [26.1445, 91.7362]
}

predictive_rows = []
np.random.seed(42)

for region, (lat, lon) in predictive_corridor_seeds.items():
    lats = np.random.normal(lat, 0.35, 25)
    lons = np.random.normal(lon, 0.35, 25)
    for lt, ln in zip(lats, lons):
        predictive_rows.append({"latitude": lt, "longitude": ln})

df_predictive = pd.DataFrame(predictive_rows)
df_combined = pd.concat([df_real, df_predictive], ignore_index=True)

print(f"{len(df_predictive)}")
print(f"{len(df_combined)}")

def assign_macro_zone(row):
    lat, lon = row['latitude'], row['longitude']
    if lon > 89.0: return 'NorthEast'
    elif lat >= 24.5: return 'North'
    elif lat <= 15.0: return 'South'
    elif lon < 77.0: return 'West'
    elif lon > 82.5: return 'East'
    else: return 'Central'

df_combined['macro_zone'] = df_combined.apply(assign_macro_zone, axis=1)

zone_allocations = {
    'North': 22, 'West': 16, 'Central': 14, 
    'East': 12, 'South': 14, 'NorthEast': 2
}

cluster_centers = []

for zone, n_hubs in zone_allocations.items():
    zone_data = df_combined[df_combined['macro_zone'] == zone]
    coords = zone_data[['latitude', 'longitude']]
    
    if len(coords) >= n_hubs:
        kmeans = KMeans(n_clusters=n_hubs, random_state=42, n_init=10)
        kmeans.fit(coords)
        cluster_centers.extend(kmeans.cluster_centers_)

cluster_centers = np.array(cluster_centers)

map1 = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles='CartoDB positron')
for _, row in df_real.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=5, color='blue', fill=True, fill_opacity=0.7,
        popup=f"<b>Existing Station</b><br>Lat: {row['latitude']:.4f}<br>Lon: {row['longitude']:.4f}",
        tooltip="Existing Station"
    ).add_to(map1)
map1.save("india_ev_step1_real.html")

map2 = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles='CartoDB positron')
for _, row in df_real.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=5, color='blue', fill=True, fill_opacity=0.7,
        popup=f"<b>Existing Station</b><br>Lat: {row['latitude']:.4f}<br>Lon: {row['longitude']:.4f}",
        tooltip="Existing Station"
    ).add_to(map2)
for _, row in df_predictive.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=5, color='orange', fill=True, fill_opacity=0.7,
        popup=f"<b>Simulated Demand</b><br>Lat: {row['latitude']:.4f}<br>Lon: {row['longitude']:.4f}",
        tooltip="Simulated Demand"
    ).add_to(map2)
map2.save("india_ev_step2_forecast.html")

map3 = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles='CartoDB positron')
for idx, (lat, lon) in enumerate(cluster_centers):
    folium.Marker(
        location=[lat, lon],
        popup=f"<b>⚡ National Strategic Hub #{idx + 1}</b><br>Lat: {lat:.4f}, Lon: {lon:.4f}",
        icon=folium.Icon(color='red', icon='bolt', prefix='fa')
    ).add_to(map3)
    folium.Circle(
        location=[lat, lon], radius=25000, color='blue', weight=1.2,
        dash_array='4, 4', fill=True, fill_color='blue', fill_opacity=0.06
    ).add_to(map3)
map3.save("india_ev_final_network.html")

df_hubs = pd.DataFrame(cluster_centers, columns=['latitude', 'longitude'])
df_hubs.index.name = 'hub_id'
csv_filename = "optimal_hub_coordinates.csv"
df_hubs.to_csv(csv_filename)