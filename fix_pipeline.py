import re

with open('main_pipeline.py', 'r', encoding='utf-8') as f:
    code = f.read()

new_logic = '''# Map 1: Current Infrastructure (Real Points)
map1 = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles='CartoDB positron')
for _, row in df_real.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']], 
        radius=3, color='blue', fill=True, fill_opacity=0.6,
        popup=f"<b>Existing Station</b><br>Lat: {row['latitude']:.4f}<br>Lon: {row['longitude']:.4f}",
        tooltip="Click for coordinates"
    ).add_to(map1)
map1.save("india_ev_step1_real.html")
print("Step 1 Map saved (Current Stations).")

# Map 2: Current + Forecasted Demand
map2 = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles='CartoDB positron')
for _, row in df_real.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']], 
        radius=3, color='blue', fill=True, fill_opacity=0.6,
        popup=f"<b>Existing Station</b><br>Lat: {row['latitude']:.4f}<br>Lon: {row['longitude']:.4f}",
        tooltip="Existing Station"
    ).add_to(map2)
for _, row in df_predictive.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']], 
        radius=3, color='orange', fill=True, fill_opacity=0.6,
        popup=f"<b>Simulated Demand</b><br>Lat: {row['latitude']:.4f}<br>Lon: {row['longitude']:.4f}",
        tooltip="Simulated Demand"
    ).add_to(map2)
map2.save("india_ev_step2_forecast.html")
print("Step 2 Map saved (Current + Forecasted).")'''

code = re.sub(r'# Map 1: Current Infrastructure.*?print\("Step 2 Map saved.*?\.\)"\n', new_logic + '\n', code, flags=re.DOTALL)
if "tooltip=" not in code:
    code = re.sub(r'# Map 1: Current Infrastructure.*?print\("Step 2 Map saved.*?\.\)', new_logic, code, flags=re.DOTALL)

with open('main_pipeline.py', 'w', encoding='utf-8') as f:
    f.write(code)
