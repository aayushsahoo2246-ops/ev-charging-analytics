import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re

df = pd.read_csv("hyderabad_consumption_master.csv")

print(df['source_file'].unique())

def extract_month(filename):
    filename = str(filename)
    months = {
        'jan': 'Jan', 'feb': 'Feb', 'mar': 'Mar', 'apr': 'Apr',
        'may': 'May', 'jun': 'Jun', 'jul': 'Jul', 'aug': 'Aug',
        'sep': 'Sep', 'oct': 'Oct', 'nov': 'Nov', 'dec': 'Dec'
    }
    for key, val in months.items():
        if re.search(key, filename, re.IGNORECASE):
            return val
    return None

df['Month'] = df['source_file'].apply(extract_month)

monthly_summary = df.groupby('Month', as_index=False)['units'].sum()

month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
monthly_summary['Month'] = pd.Categorical(monthly_summary['Month'], categories=month_order, ordered=True)
monthly_summary = monthly_summary.sort_values('Month').dropna(subset=['Month'])

print(monthly_summary.to_string(index=False))

plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")

ax = sns.barplot(data=monthly_summary, x='Month', y='units', palette="Blues_d")

plt.title("Hyderabad EV Charging Station Energy Consumption (2024)", fontsize=14, fontweight='bold')
plt.xlabel("Month (2024)", fontsize=12)
plt.ylabel("Total Energy Consumed (Units / kWh)", fontsize=12)

for p in ax.patches:
    height = p.get_height()
    if height > 0:
        ax.annotate(f'{int(height):,}',
                    (p.get_x() + p.get_width() / 2., height),
                    ha='center', va='bottom',
                    fontsize=10, fontweight='bold',
                    xytext=(0, 5), textcoords='offset points')

plt.tight_layout()

output_chart = "hyderabad_ev_consumption_2024.png"
plt.savefig(output_chart, dpi=300)
print(f"Chart successfully saved as '{output_chart}'!")
plt.show()