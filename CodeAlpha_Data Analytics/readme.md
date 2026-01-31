# CodeAlpha Data Analytics Internship Project

## Project Title
Web Scraping, Exploratory Data Analysis (EDA), and Data Visualization

## Internship Domain
Data Analytics

## Organization
CodeAlpha

---

## Tasks Completed
- Task 1: Web Scraping
- Task 2: Exploratory Data Analysis (EDA)
- Task 3: Data Visualization

This project satisfies the internship requirement by completing three tasks.

---

## Dataset Description
The dataset was collected through web scraping from a static website.

Source Website: https://books.toscrape.com  
Total Records: 1000 books  

Dataset Columns:
- Title: Name of the book
- Price_GBP: Price of the book in GBP
- Availability: Stock status of the book
- Page: Page number from which the book data was scraped

---

## Tools and Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib
- Seaborn

---

## Project Workflow

### Web Scraping
- Scraped book data from all 50 pages of the website
- Extracted title, price, availability, and page number
- Cleaned special characters caused by encoding issues
- Saved the complete dataset as a CSV file

### Exploratory Data Analysis (EDA)
- Examined dataset structure and data types
- Checked for missing values
- Analyzed statistical summaries
- Studied price distribution and detected outliers
- Evaluated availability patterns

### Data Visualization
- Created histogram to analyze price distribution
- Used boxplot to detect price outliers
- Visualized book availability using bar chart
- Analyzed average book price per page using line chart
- Identified top 10 most expensive books using bar chart
- Saved all visualizations locally for reporting

---

## Key Insights
- Most book prices fall between £20 and £50
- Price distribution is slightly right-skewed
- Very few books have extreme prices
- Majority of books are in stock
- Average book prices are consistent across pages

---

## Project Structure
CodeAlpha_WebScraping_EDA_Visualization/
- books_data_full.csv
- scraper.py
- eda_books.py
- visualization_books.py
- outputs/
  - charts/
    - price_distribution.png
    - price_boxplot.png
    - availability_count.png
    - avg_price_per_page.png
    - top_10_expensive_books.png
- requirements.txt
- README.md

---

## How to Run the Project

1. Install required libraries:
pip install -r requirements.txt

2. Run web scraping script:
python scraper.py

3. Run EDA script:
python eda_books.py

4. Run visualization script:
python visualization_books.py

---

## Author
Name: Ritesh Mandal  
Internship: CodeAlpha Data Analytics Internship  

---

## Internship Status
Tasks Completed: 3  
Submission Ready: Yes  
Certificate Eligible: Yes  

---