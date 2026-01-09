# -----------------------------------
# CodeAlpha Internship – Task 1
# Web Scraping & Data Analysis
# Author: Samuel
# -----------------------------------

import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# STEP 1: SCRAPE DATA FROM WEBSITE
# -----------------------------------

base_url = "http://books.toscrape.com/catalogue/page-{}.html"

titles = []
prices = []
ratings = []
availability = []

# Scrape first 5 pages
for page in range(1, 6):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        # Title
        titles.append(book.h3.a["title"])

        # Price (remove £ early)
        price = book.find("p", class_="price_color").text.replace("£", "")
        prices.append(price)

        # Rating (word format)
        rating = book.p["class"][1]
        ratings.append(rating)

        # Availability
        avail = book.find("p", class_="instock availability").text.strip()
        availability.append(avail)

# -----------------------------------
# STEP 2: CREATE DATAFRAME
# -----------------------------------

df = pd.DataFrame({
    "Title": titles,
    "Price (£)": prices,
    "Rating": ratings,
    "Availability": availability
})

# -----------------------------------
# STEP 3: DATA CLEANING
# -----------------------------------

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fix encoding issue and convert price to float
df["Price (£)"] = (
    df["Price (£)"]
    .str.replace("Â", "", regex=False)
    .str.strip()
    .astype(float)
)

# -----------------------------------
# STEP 4: CONVERT RATINGS TO NUMBERS
# -----------------------------------

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating"] = df["Rating"].map(rating_map)

# -----------------------------------
# STEP 5: SIMPLE DATA ANALYSIS
# -----------------------------------

# Average book price
average_price = df["Price (£)"].mean()
print(f"Average Book Price: £{average_price:.2f}")

# Count of books by rating
rating_counts = df["Rating"].value_counts().sort_index()
print("\nBooks by Rating:")
print(rating_counts)

# -----------------------------------
# STEP 6: BASIC VISUALIZATION
# -----------------------------------

plt.figure()
rating_counts.plot(kind="bar")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.title("Distribution of Book Ratings")
plt.show()

# -----------------------------------
# STEP 7: SAVE DATASET
# -----------------------------------

df.to_csv("books_dataset.csv", index=False)

# Show final data types
print("\nData Types:")
print(df.dtypes)

print("\nWeb scraping, cleaning, and analysis completed successfully!")
