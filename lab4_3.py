import sys
import numpy as np
import pandas as pd


def main():
     input_data = sys.stdin.read().splitlines()
     if not input_data:
      return

     n = int(input_data[0].strip())
     data = []

     for i in range(1, n + 1):
      parts = input_data[i].split()
     category = parts[0]
     val = parts[1]
     data.append({"category": category, "value": val})

     df = pd.DataFrame(data)

  # Convert value column to numeric data (replacing 'NA' with NaN)
     df["value"] = pd.to_numeric(df["value"].replace("NA", np.nan))

  # Count missing values filled
     missing_count = df["value"].isna().sum()
     print(f"Missing Values Filled: {missing_count}")

  # Replace each missing value with the mean of available values in its category
     df["value"] = df["groupby"] = df["value"].fillna(
      df.groupby("category")["value"].transform("mean")
  )
     df = df.drop(columns=["groupby"])

  # Save the cleaned records as cleaned_data.csv
     df.to_csv("cleaned_data.csv", index=False)

  # Display the final average for each category in alphabetical order, with exactly two decimal places
     summary = df.groupby("category")["value"].mean().sort_index()

     print("Final Category Averages:")
     for cat, avg in summary.items():
      print(f"{cat}: {avg:.2f}")


if __name__ == "__main__":
  main()