import sys
import pandas as pd


def main():
  input_data = sys.stdin.read().splitlines()
  if not input_data:
    return

  n = int(input_data[0].strip())
  records = []

  for i in range(1, n + 1):
    parts = input_data[i].split()
    name = parts[0]
    marks = int(parts[1])
    attendance = float(parts[2])
    records.append({"name": name, "marks": marks, "attendance": attendance})

  df = pd.DataFrame(records)

  if not df.empty:
    eligible_df = df[(df["marks"] >= 60) & (df["attendance"] >= 75)]
  else:
    eligible_df = pd.DataFrame(columns=["name", "marks", "attendance"])

  if eligible_df.empty:
    print("No Eligible Students")
  else:
    eligible_df = eligible_df.sort_values(
        by=["marks", "name"], ascending=[False, True]
    )
    print("Eligible Records:")
    print(eligible_df.to_string(index=False))
    print(f"Total Eligible Count: {len(eligible_df)}")


if __name__ == "__main__":
  main()