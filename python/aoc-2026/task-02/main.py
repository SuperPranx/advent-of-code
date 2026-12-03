print("Advent of Code 2026 - Day 02")
print("Designation: Fulminating Farmland")

colors: list[str] = ["r", "o", "y", "g", "b", "v"]

mapping: dict[str,dict[str,int]] = {}
for a in range(len(colors)):
  if colors[a] not in mapping:
    mapping[colors[a]] = {}
  for b in range(len(colors)):
    if a == b:
      mapping[colors[a]][colors[b]] = len(colors)
    elif a < b:
      mapping[colors[a]][colors[b]] = b - a
    else:
      mapping[colors[a]][colors[b]] = b - a + len(colors)

color_counts: dict[str,int] = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}

with open("./input.txt", "r") as file:
  path_length: int = 0
  path: str = file.readline()
  current: str = "r"
  for next in path:
    color_counts[next] += 1
    path_length += mapping[current][next]
    current = next

  new_length = color_counts["r"] * 6
  current = "r"
  new_path = ""
  for x in range(color_counts["r"]):
    new_path += "r"

  for i in range(5, 0, -1):
    if color_counts[colors[i]] > 0:
      new_length += mapping[current][colors[i]] + (color_counts[colors[i]] - 1) * 6
      for y in range(color_counts[colors[i]]):
        new_path += colors[i]
      current = colors[i]

  print(f"Path: {path}")
  print(f"Original path length: {path_length}")
  print("-------------------------")
  print(f"New path: {new_path}")
  print(f"New path length: {new_length}")
