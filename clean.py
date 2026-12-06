

# Reflection
# 1) Filling missing values feels the most ambiguous to me because replacing missing information with an average may affect the accuracy of the data. I would want to know why the values are missing and whether the average represents the actual orders.

# 2) My comments explain why each cleaning decision was made. I included explanations for removing missing identifiers, filling numeric values, and keeping negative revenue from returns.

# 3) The most unexpected issue was the quantity of 9,999 because a single incorrect entry can significantly inflate total revenue. This demonstrates why businesses should inspect their data before using it to make decisions.


import pandas as pd


# Exercise 1 - Inspect
print("\nExercise 1")

df = pd.read_csv("data/messy_sales.csv")

print("Original dataset shape:", df.shape)

df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nPercentage of missing values:")
print((df.isnull().mean() * 100).round(2))

# Data quality issues to inspect:
# 1. Unit Price contains currency symbols and commas, causing
#    prices to be stored as text instead of numeric values.
# 2. Order Date contains inconsistent date formats and invalid
#    entries, preventing reliable date analysis.
# 3. Missing identifiers and numeric values can make sales
#    records incomplete and revenue calculations inaccurate.


# Exercise 2 - Standardize column names
print("\nExercise 2")

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())


# Exercise 3 - Handle missing values
print("\nExercise 3")

print("Shape before cleaning:", df.shape)

# Drop missing essential identifiers because these orders
# cannot be reliably identified or placed on a timeline.

df = df.dropna(subset=["order_id", "order_date"]).copy()

# Remove currency formatting before calculating the mean.

df["unit_price"] = (
    df["unit_price"]
    .astype("string")
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["unit_price"] = pd.to_numeric(
    df["unit_price"], errors="coerce"
)

df["quantity_sold"] = pd.to_numeric(
    df["quantity_sold"], errors="coerce"
)

# Fill missing numeric values with the mean to preserve
# usable records rather than deleting entire transactions.
# Exclude the known 9999 placeholder from the quantity mean.

price_mean = df["unit_price"].mean()

quantity_mean = df.loc[
    df["quantity_sold"] != 9999, "quantity_sold"
].mean()

df["unit_price"] = df["unit_price"].fillna(price_mean)

# Quantities must represent whole units, so round the mean.

df["quantity_sold"] = df["quantity_sold"].fillna(
    round(quantity_mean)
)

print("Shape after cleaning:", df.shape)

print("\nRemaining missing values:")
print(df.isnull().sum())


# Exercise 4 - Fix types
print("\nExercise 4")

df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce"
)

print("Dates converted to NaT:",
      df["order_date"].isna().sum())

df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print("\nUpdated data types:")
print(df.dtypes)


# Exercise 5 - Check duplicates
print("\nExercise 5")

duplicate_count = df.duplicated().sum()

print("Duplicate rows:", duplicate_count)

# Remove duplicate records to prevent counting the same
# transaction more than once in sales reports.

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)


# Exercise 6 - Describe
print("\nExercise 6")

print("Descriptive statistics before removing placeholders:")
print(df.describe())

# Suspicious statistic 1:
# A maximum quantity of 9999 is unusually high and represents
# a placeholder entered into the system rather than a real sale.
# Keeping these rows would artificially inflate sales revenue.

# Suspicious statistic 2:
# Negative revenue may initially appear to be an error, but
# it represents customer returns and refunds. These records
# must remain because they affect actual business revenue.

print("Negative revenue records:",
      (df["revenue"] < 0).sum())

placeholder_count = (df["quantity_sold"] == 9999).sum()

print("Placeholder rows removed:", placeholder_count)

df = df[df["quantity_sold"] != 9999].copy()

print("\nStatistics after removing placeholders:")
print(df.describe())

print("\nFinal cleaned shape:", df.shape)


# Exercise 7 - Save
print("\nExercise 7")

df.to_csv("data/clean_sales.csv", index=False)

print("Cleaned sales CSV saved successfully.")

# CSV files do not preserve datetime data types.

reloaded = pd.read_csv("data/clean_sales.csv")

print("\nReloaded without parse_dates:")
reloaded.info()

# Parse the order_date column explicitly so it can be
# used for date-based analysis and charts in Lab 15.

reloaded_dates = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print("\nReloaded with parse_dates:")
reloaded_dates.info()

print("\nFinal dataset shape:", reloaded_dates.shape)

print("\nLab 14 completed successfully.")
