with open("data.txt") as file:
  data = file.read().splitlines()

# Ideas:
  # Find the line with shovel on it
  # First step is get all the data into a hashmap
  # 3 types of data
    # LOC: ["at", "{X},{Y}"]
    # LOC: ["from", (X, Y), LOC2]
    # LOC: ["between", LOC1, LOC2]

# Data prep
locationMapData = {}

for l in data:
  l = l.split()
  if l[2] == "at":
    locationMapData[l[0]] = ["at", l[3]]
  elif l[2] == "between":
    locationMapData[l[0]] = ["between", l[3], l[5]]
  else:
    locationMapData[l[0]] = ["from", l[2], l[4]]

def findCoord(node):
  info = locationMapData[node]
  if info[0] == "at":
    x, y = info[1].split(",")
    return [int(x), int(y)]
  elif info[0] == "between":
    leftLoc = findCoord(info[1])
    rightLoc = findCoord(info[2])
    return [(leftLoc[0] + rightLoc[0])/2, (leftLoc[1] + rightLoc[1])/2]
  else:
    fromLoc = findCoord(info[2])
    dx, dy = info[1].split(",")

    if dx[0] == "-":
      x = fromLoc[0] - int(dx[1:])
    else:
      x = fromLoc[0] + int(dx[1:])

    if dy[0] == "-":
      y = fromLoc[1] - int(dy[1:])
    else:
      y = fromLoc[1] + int(dy[1:])

    return [x, y]

print(findCoord("SHOVEL"))
