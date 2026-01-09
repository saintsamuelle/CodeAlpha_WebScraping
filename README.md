
# Web Scraping and Data Analysis using Python

This project was completed as **Task 1** of the **CodeAlpha Data Analytics Internship**.  
The objective of the project is to demonstrate practical web scraping skills, data cleaning, and basic data analysis using Python.

---

## 📌 Project Overview

Web scraping is a key skill in data analytics, especially when datasets are not readily available.  
In this project, data was extracted from a public e-commerce website, cleaned, analyzed, and visualized to generate meaningful insights.

---

## 🎯 Objectives

- Extract structured data from a public website using Python
- Create a clean and analyzable dataset
- Handle real-world data issues such as encoding errors
- Perform basic statistical analysis
- Visualize trends and patterns in the data

---

## 🌐 Data Source

- **Website:** Books to Scrape  
- A public website designed for practicing web scraping  
- Contains multiple pages of book listings with prices, ratings, and availability

---

## 🛠 Tools & Technologies Used

- **Python**
- **Requests** – for HTTP requests
- **BeautifulSoup** – for HTML parsing
- **Pandas** – for data manipulation and cleaning
- **Matplotlib** – for data visualization

---

## 📊 Dataset Description

The final dataset contains the following columns:

| Column Name | Description |
|------------|-------------|
| Title | Name of the book |
| Price (£) | Price of the book |
| Rating | Book rating (1–5) |
| Availability | Stock availability status |

The dataset is stored in CSV format for easy reuse in further analysis.

---

## 🧹 Data Cleaning & Processing

The following data cleaning steps were performed:

- Removal of duplicate records
- Handling of encoding-related characters in price values
- Conversion of price data to numerical format
- Conversion of book ratings from text format to numerical values

---

## 📈 Data Analysis Performed

- Computed the **average book price**
- Analyzed the **distribution of book ratings**
- Visualized rating distribution using a bar chart

### Sample Results:
- Average Book Price: **£34.56**
- Ratings were fairly evenly distributed across categories

---

