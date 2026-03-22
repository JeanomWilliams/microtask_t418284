import pandas as pd
import re

def clean_csv_urls(input_file, output_file, url_col='urls'):
    
    """Cleans a CSV file by extracting URLs from a specified column and saving the cleaned data to a new CSV file."""
    
    try:
        # 1. Load the CSV file
        # 'on_bad_lines' handles rows with too many commas automatically
        df = pd.read_csv(input_file, on_bad_lines='skip')

        if url_col not in df.columns:
            print(f"Error: Column '{url_col}' not found.")
            return

        # 2. Regex to isolate the URL
        url_pattern = r'(https?://[^\s,]+)'

        # 3. Clean the column by extracting only the matched URL
        # This'de-delimits' the URL from any extra field data
        df[url_col] = df[url_col].astype(str).str.extract(url_pattern)

        # 4. Save to a new CSV file
        df.to_csv(output_file, index=False)
        print(f"Success! Cleaned data saved to: {output_file}")

    except Exception as e:
        print(f"An error occurred: {e}")


clean_csv_urls('Task 2 - Intern.csv', 'cleaned_data.csv', url_col='urls')
