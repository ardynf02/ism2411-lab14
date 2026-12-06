
# ISM2411 Lab 14 — Clean a Messy Sales CSV

## Student Information
- **Name:** Ardyn Fernandez
- **Semester:** Fall 2026
- **Instructor:** Markum Reed

## About This Repository

This repository contains Python exercises completed for Lab 14 of ISM2411 — Python for Business. This lab focuses on identifying data quality issues, cleaning missing values, correcting data types, removing duplicates, and preparing business data for further analysis using pandas.

## Lab Exercises

- **Exercise 1:** Inspecting data quality and missing values
- **Exercise 2:** Standardizing column names
- **Exercise 3:** Handling missing values
- **Exercise 4:** Correcting data types and calculating revenue
- **Exercise 5:** Identifying and removing duplicate records
- **Exercise 6:** Analyzing descriptive statistics and removing invalid placeholders
- **Exercise 7:** Exporting and verifying the cleaned dataset

## Repository Files

- **clean.py** — Python script containing Exercises 1–7
- **data/messy_sales.csv** — Original sales dataset containing 4,800 rows
- **data/clean_sales.csv** — Cleaned sales dataset for further analysis in Lab 15

## Requirements

- Python 3
- pandas

Install pandas using:

```bash
python -m pip install pandas
```

## How to Run

Open the repository in your terminal and enter:

```bash
python clean.py
```

## Reflection

### 1. Handling Missing Values

Filling missing values feels the most ambiguous to me because replacing missing information with an average may affect the accuracy of the data. I would want to understand why the values are missing and whether the average represents the actual orders.

### 2. Documenting Cleaning Decisions

My comments explain why each cleaning decision was made rather than simply describing the action. This allows other users to understand the reasoning behind the changes and evaluate whether they are appropriate.

### 3. Unexpected Findings

The most unexpected issue was the quantity of 9,999 because a single incorrect entry can significantly inflate total revenue. This demonstrates the importance of inspecting and cleaning business data before using it to make decisions.
