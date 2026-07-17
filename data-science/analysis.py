"""Exploratory analysis helpers. Each challenge issue asks you to implement ONE function below."""

import pandas as pd
import matplotlib.pyplot as plt

def load_data(path="dataset.csv"):
    return pd.read_csv(path)

df = load_data()

def total_by_category(df):

    """TODO: return total `amount` grouped by `category` (see issue)."""

    return df.groupby("category")["amount"].sum()

def plot_by_region(df):

    """TODO: create a bar chart of total amount by region (see issue)."""
    total_regions = df.groupby("region")["amount"].sum()
   
    total_regions.plot(kind="bar", figsize=(6, 3))

    plt.title("Total By region")
    plt.xlabel("Regions")
    plt.ylabel("Totals")
    plt.xticks(rotation=45)
    plt.show()

def filter_by_region(df, region):
    return df[df["region"] == region] 
