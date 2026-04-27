import os
import pandas as pd
import glob

data_dir = r"d:\Projects\EbolaX\data"
synthetic_file = os.path.join(data_dir, "synthetic_dataset.csv")

# Load synthetic
df_list = []
if os.path.exists(synthetic_file):
    df_synthetic = pd.read_csv(synthetic_file)
    df_list.append(df_synthetic)
    print(f"Loaded {len(df_synthetic)} rows from synthetic_dataset.csv")

# Columns we care about
required_cols = ["Temperature", "Platelets", "WBC", "AST", "Creatinine", "Has_Ebola"]
required_cols_lower = [c.lower() for c in required_cols]

excel_files = glob.glob(os.path.join(data_dir, "*.xls*"))

for file in excel_files:
    try:
        print(f"Reading {os.path.basename(file)}...")
        df = pd.read_excel(file)
        
        # Check column names mapping
        cols = list(df.columns)
        cols_lower = [str(c).lower() for c in cols]
        
        mapping = {}
        for req, req_l in zip(required_cols, required_cols_lower):
            match = None
            for c, cl in zip(cols, cols_lower):
                if req_l in cl or cl in req_l:
                    match = c
                    break
            if match:
                mapping[req] = match
        
        # If we found at least Has_Ebola and some other columns
        if "Has_Ebola" in mapping:
            temp_df = pd.DataFrame()
            for req in required_cols:
                if req in mapping:
                    temp_df[req] = pd.to_numeric(df[mapping[req]], errors='coerce')
            
            if len(temp_df.columns) >= len(required_cols):
                # Drop anomalies (NaNs)
                temp_df = temp_df.dropna()
                if len(temp_df) > 0:
                    df_list.append(temp_df)
                    print(f"-> Added {len(temp_df)} clinical rows from {os.path.basename(file)}")
                else:
                    print(f"-> Skipping {os.path.basename(file)}: All rows were anomalies/empty.")
            else:
                print(f"-> Skipping {os.path.basename(file)}: Missing essential clinical columns.")
        else:
            print(f"-> Skipping {os.path.basename(file)}: Missing target 'Has_Ebola' column. Likely an aggregate report.")
            
    except Exception as e:
        print(f"-> Error reading {os.path.basename(file)}: {e}")

if df_list:
    combined = pd.concat(df_list, ignore_index=True)
    # Ensure columns match what MATLAB expects exactly
    combined = combined[required_cols]
    output_path = os.path.join(data_dir, "combined_dataset.csv")
    combined.to_csv(output_path, index=False)
    print(f"\nSUCCESS: Combined datasets into {output_path}. Total rows ready for MATLAB: {len(combined)}")
else:
    print("No valid datasets found to combine.")
