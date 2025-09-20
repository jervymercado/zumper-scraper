# Scrapes apartment listings from Zumper and saves them to a CSV file.

import requests
import pandas as pd

# API endpoint
url = "https://www.zumper.com/api/svc/inventory/v1/listables/maplist/search"

# Request payload
payload = {
    "url": "san-francisco-ca",  # City to search
    "limit": 25,                # Number of listings
    "propertyTypes": {"exclude": [16, 17]},  # Exclude some types
    "external": True,
    "offset": 0,                 # Start at first listing
    "descriptionLength": 580
}

# Request headers to look like a browser
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "accept": "application/json",
    "content-type": "application/json",
}

# Send request to Zumper API
resp = requests.post(url, headers=headers, json=payload)
resp.raise_for_status()  # Stop if request failed

# Get JSON data
data = resp.json()
listings = data.get("listables", [])  # Get list of apartments

# Function to show ranges nicely (e.g., 1–2)
def format_range(min_val, max_val):
    if min_val and max_val and min_val != max_val:
        return f"{min_val}–{max_val}"  # Use en dash
    return min_val or max_val or "N/A"

parsed = []  # List to store cleaned data

# Go through each listing
for l in listings:
    listing_id = l.get("listing_id")
    title = l.get("building_name") or l.get("address") or "N/A"

    # Price with fallback
    raw_price = l.get("price") or l.get("min_price") or l.get("max_price")
    price = f"${raw_price}" if raw_price else "N/A"

    # Full address
    location = f"{l.get('address', '')}, {l.get('city', '')}, {l.get('state', '')}"

    # Bedrooms and bathrooms with range support
    bedrooms = format_range(l.get("min_bedrooms"), l.get("max_bedrooms"))
    bathrooms = format_range(l.get("min_bathrooms"), l.get("max_bathrooms"))

    # Fallback if no range info
    if bedrooms == "N/A":
        bedrooms = l.get("bedrooms") or l.get("beds") or "N/A"
    if bathrooms == "N/A":
        bathrooms = l.get("bathrooms") or l.get("baths") or "N/A"

    # Listing link
    link = (
        f"https://www.zumper.com/apartments-for-rent/{l.get('city_state','')}/{listing_id}"
        if listing_id else "N/A"
    )

    # Add to parsed list
    parsed.append({
        "Title": title,
        "Price": price,
        "Location": location,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Link": link
    })

# Convert to DataFrame
df = pd.DataFrame(parsed)

# Save CSV (UTF-8 so Excel shows special characters correctly)
df.to_csv("zumper_listings.csv", index=False, encoding="utf-8-sig")

print(f"✅ Saved {len(df)} listings to zumper_listings.csv")
