import pandas as pd
import glob
import os

# 1. Target the folder where your monthly files are saved
folder_path = "hyderabad_consumption"

# 2. Find all CSV files inside that specific folder
csv_files = glob.glob(os.path.join(folder_path, "*.csv"))
print(f"Found {len(csv_files)} CSV files in the '{folder_path}' folder.")

# 3. Read and merge all files into a single DataFrame
df_list = []
for file in csv_files:
    temp_df = pd.read_csv(file)
    # Add a column for the filename so you know which month the data came from
    temp_df['source_file'] = os.path.basename(file)
    df_list.append(temp_df)

# Combine everything together
master_df = pd.concat(df_list, ignore_index=True)

# 4. Clean up any completely empty rows that might have snuck in during the merge
master_df.dropna(how='all', inplace=True)

# 5. Save the compiled dataset to your main project directory
output_filename = "hyderabad_consumption_master.csv"
master_df.to_csv(output_filename, index=False)

# 6. Verify the data
print("\n--- Compilation Complete ---")
print(f"Total rows: {len(master_df)}")
print(f"Saved as: {output_filename}")
print("\nColumns available for your time-series analysis:")
print(master_df.columns.tolist())