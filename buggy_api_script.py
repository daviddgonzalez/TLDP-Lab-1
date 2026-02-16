"""
Lab 1 — Part 2 Starter (BUGGY ON PURPOSE)
API: Cat Facts — https://catfact.ninja/
Goal: Fetch ONE cat fact and save it to data/cat_fact.txt

❗ Your job: run this script, read the error(s), consult the docs linked above,
fix the bugs, and add brief comments explaining each fix.

Hints:
- Check the endpoint path (facts vs. fact)
- Verify keys in the JSON payload
- Ensure timeouts and types are correct
- Make sure files/directories exist before writing
- Double‑check typos in file names and variables
"""

import json
import requests # Missing import to act make API call

API_URL = "https://catfact.ninja/fact"  # Made the endpoint fact instead of facts

def get_cat_fact():
    """Fetch a single cat fact string from the API and return it."""
    # NOTE: There may be a few bugs below. Read errors carefully!
    resp = requests.get(API_URL, timeout=5)  # timeout should be int 5 not string
    data = resp.json()

    # Expecting the payload to contain the fact text at data["fact"]
    fact = data["fact"]

    return fact

def save_fact_to_file(text):
    """Save the provided text to data/cat_fact.txt"""
    try:
        out_path = "data/cat_fact.txt"
        # created data folder
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
        print("Saved to cat_fact.txt")  # changed from .tx to .txt
    except IOError as err: #File related errors - No file permissions, misspellings etc.
        print(f"File Error: {err}")    

def main():
    fact = get_cat_fact()
    # Add a simple guard so we don't write None/empty strings
    if fact and isinstance(fact, str):
        save_fact_to_file(fact)
    else:
        print("No fact fetched. Check API response structure.")

if __name__ == "__main__":
    main()
