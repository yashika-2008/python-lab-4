import numpy as np


def main():
  import sys

  input = sys.stdin.read
  data = input().split()
  if not data:
    return

  n = int(data[0])
  arr = np.array([int(x) for x in data[1 : n + 1]])

  print(f"Maximum: {arr.max()}")
  print(f"Minimum: {arr.min()}")
  print(f"Mean: {arr.mean():.2f}")

  sliced = arr[1::2]
  print(f"Sliced Elements: {sliced.tolist()}")

  added_arr = arr + 5
  print(f"Added Array: {added_arr.tolist()}")


if __name__ == "__main__":
  main()