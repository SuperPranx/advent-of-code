import sys

print("Advent of Code 2026 - Task 01")

def catFile(file_name: str) -> None:
  with open(file_name, "r") as file:
    print(file.read())

catFile(sys.argv[1])