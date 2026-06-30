import os
import pandas as pd
import requests

query_url = "https://data.ny.gov/resource/39hk-dx4f.json"
print("Fetching live data...")

try:
    response = requests.get(query_url)
    response.raise_for_status()
    df = pd.DataFrame(response.json())

    # Map the short codes to full borough names for clean file names
    borough_map = {
        "M": "Manhattan",
        "B": "Brooklyn",
        "Q": "Queens",
        "Bx": "Bronx",
        "SI": "Staten Island",
    }
    df["borough_name"] = df["borough"].map(borough_map)

    # Fill any missing borough values with 'Unknown' just in case
    df["borough_name"] = df["borough_name"].fillna("Unknown")

    print("\nSplitting data and saving CSV files to Desktop...")

    # Group data by borough and export separate files
    for borough, group_df in df.groupby("borough_name"):
        # Format the file name cleanly
        filename = f"{borough.replace(' ', '_')}_accessibility.csv"
        output_path = f"/Users/sasha/Desktop/{filename}"

        # Drop the helper column if you want to keep the raw data clean
        export_df = group_df.drop(columns=["borough_name"])

        # Save to CSV
        export_df.to_csv(output_path, index=False)
        print(f"-> Saved: {filename} ({export_df.shape[0]} stations)")

    print("\nAll files successfully generated on your Desktop!")

except Exception as e:
    print(f"Error occurred: {e}")