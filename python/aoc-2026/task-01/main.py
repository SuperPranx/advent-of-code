print("Advent of Code 2026 - Day 01")
print("Designation: Dusty Shed")

def convert_to_list(counts: dict[int, int]) -> list[tuple[int,int]]:
  result: list[tuple[int,int]] = []
  for id in counts:
    result.append((id, counts[id]))
  return result

with open("./input.txt", "r") as file:
  counts: dict[int,int] = {}
  for line in file:
    id = int(line)
    if id not in counts:
      counts[id] = 0
    counts[id] += 1

  count_list = convert_to_list(counts)
  count_list = sorted(count_list, reverse=True, key=lambda x: x[1])

  print(f"Result 1: {count_list[0][0] * count_list[1][0] * count_list[2][0]}")
  print(f"Result 2: {count_list[-1][0] * count_list[-2][0] * count_list[-3][0]}")