import pandas as pd
import requests

def check_cleaned_urls(file_path, url_col='urls'):
    try:
        # 1. Load the cleaned CSV
        df = pd.read_csv(file_path)
        
        if url_col not in df.columns:
            print(f"Error: Column '{url_col}' not found.")
            return

        # 2. Iterate through the cleaned URLs
        # .dropna() ensures we skip empty rows
        for url in df[url_col].dropna():
            url = str(url).strip()
            
            try:
                # Use GET to get the full response
                response = requests.get(url, timeout=10, allow_redirects=True)
                
                # Print the status code followed by the URL
                print(f"({response.status_code}) {url}")
                
            except requests.RequestException as e:
                # Handle timeouts, DNS errors, or broken links
                print(f"(FAILED) {url} - Error: {type(e).__name__}")
                
    except FileNotFoundError:
        print(f"File '{file_path}' not found.")

# Usage: Replace 'cleaned_data.csv' with your filename
check_cleaned_urls('cleaned_data.csv', url_col='urls')  