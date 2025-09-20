# Zumper Apartment Listings Scraper

This Python project scrapes apartment listings from **Zumper** and saves the results into a CSV file. It's a clean example of web scraping using APIs and Python, perfect for demonstrating data collection, processing, and export skills to potential clients.  

---

## Features

- Fetches apartment listings for a specified city from Zumper.
- Extracts key information including:
  - Title / building name
  - Price
  - Full address
  - Number of bedrooms and bathrooms
  - Direct listing link
- Handles price, bedroom, and bathroom ranges gracefully.
- Saves the cleaned data into a CSV file (`zumper_listings.csv`) for easy use in Excel or other tools.
- Customizable for different cities and listing limits.

---

## Technologies Used

- Python 3.x  
- `requests` for HTTP requests  
- `pandas` for data processing and CSV export  

---

## How It Works

1. The script sends a **POST request** to Zumper's API with search parameters (city, number of listings, property types, etc.).  
2. The API response is parsed to extract relevant information.  
3. The script formats ranges for bedrooms and bathrooms, sets fallback values, and generates listing URLs.  
4. The final dataset is converted into a **CSV file** (`zumper_listings.csv`) with UT_
