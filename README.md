# Jumia Flash Sales Scraper

## Overview

This project is a Python-based web scraper that extracts product information from the Jumia Kenya Flash Sales page. It uses Selenium to automate browser actions and collect real-time product data, which is then saved into a CSV file for further analysis.

The scraper is designed to capture key deal information such as product names, prices, discounts, and other available details.

---

## Features

- Scrapes live Flash Sales products from Jumia Kenya
- Extracts key product information:
  - Product Name
  - New Price
  - Old Price
  - Percentage Discount
- Automatically saves data into a CSV file
- Handles dynamic JavaScript-loaded content using Selenium
- Simple and lightweight structure for easy modification

---

## Technologies Used

- Python 3.x
- Selenium
- WebDriver Manager
- Pandas

---

## Project Structure
python_project_3/
│
├── env/ # Virtual environment (not included in version control)
├── scraper.py # Main scraping script
├── flash_sales.csv # Output file (generated after running script)
└── README.md # Project documentation


---

## Installation

### 1. Clone or download the project

```bash
git clone https://github.com/maxmillan45/python_project_3.git

cd python_project_3



2. Create a virtual environment
python -m venv env

 3. Activate the environment

Git Bash:

source env/Scripts/activate

Command Prompt:

env\Scripts\activate

 4. Install dependencies
pip install selenium pandas webdriver-manager