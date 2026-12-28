import os

with open('main_pipeline.py', 'r', encoding='utf-8') as f:
    code = f.read()

if '# STEP 4: Build Comprehensive National Map' in code:
    code = code.split('# STEP 4: Build Comprehensive National Map')[0]
else:
    code = code.split('# STEP 4: Build Step-by-Step Maps')[0]

map_logic = '''
# =========================================================
# STEP 4: Build Step-by-Step Maps for Presentation
# =========================================================
print("\\n--- 4. Building Step-by-Step Maps ---")

map1 = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles='CartoDB positron')
for _, row in df_real.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']], radius=3, color='blue', fill=True, fill_opacity=0.6
    ).add_to(map1)
map1.save("india_ev_step1_real.html")
print("Step 1 Map saved (Current Stations).")

map2 = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles='CartoDB positron')
for _, row in df_real.iterrows():
    folium.CircleMarker(location=[row['latitude'], row['longitude']], radius=3, color='blue', fill=True, fill_opacity=0.6).add_to(map2)
for _, row in df_predictive.iterrows():
    folium.CircleMarker(location=[row['latitude'], row['longitude']], radius=3, color='orange', fill=True, fill_opacity=0.6).add_to(map2)
map2.save("india_ev_step2_forecast.html")
print("Step 2 Map saved (Current + Forecasted).")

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
print("Step 3 Map saved (Optimized Hubs).")

# =========================================================
# STEP 5: Export Optimal Hub Coordinates to CSV
# =========================================================
print("\\n--- 5. Exporting Hub Coordinates to CSV ---")
df_hubs = pd.DataFrame(cluster_centers, columns=['latitude', 'longitude'])
df_hubs.index.name = 'hub_id'
csv_filename = "optimal_hub_coordinates.csv"
df_hubs.to_csv(csv_filename)
'''

with open('main_pipeline.py', 'w', encoding='utf-8') as f:
    f.write(code + map_logic)