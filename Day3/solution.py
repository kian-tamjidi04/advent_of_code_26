with open("data.txt") as file:
  data = file.read().splitlines()

# PART I
# def search(n) -> int:
#   # coords are (currRow, currCol), (currRow, currCol + n - 1), (currRow + n - 1, currCol) and (currRow + n - 1, currCol + n - 1)
#   COORDS_TO_ADD = [(0, 0), (0, n - 1), (n - 1, 0), (n - 1, n - 1)]
#   squares = 0

#   for row in range(0, 141 - n + 1):
#     for col in range(0, 141 - n + 1):
#       isValidSquare = True
#       for r, c in COORDS_TO_ADD:
#         checkRow, checkCol = row + r, col + c
#         if data[checkRow][checkCol] != "#":
#           isValidSquare = False
#           break

#       if isValidSquare:
#         squares += 1

#   return squares


# total = 0
# for i in range(2, len(data[0]) + 1):
#   total += search(i)

# print(total)

# PART II
def isValidSquare(coords):
  for r, c in coords:
    if data[r][c] != "#":
      return False

  return True

def search(n) -> int:
  COORD_INITIAL_OFFSET = [(0, 0), (0, n - 1), (n - 1, 0), (n - 1, n - 1)]
  squares = 0

  for row in range(0, 141 - n + 1):
    for col in range(0, 141 - n + 1):
      # TODO: Need to get the translated coordinates
      for i in range(n - 1):
        coords = [
          (row + COORD_INITIAL_OFFSET[0][0], col + COORD_INITIAL_OFFSET[0][1]),
          (row + COORD_INITIAL_OFFSET[1][0], col + COORD_INITIAL_OFFSET[1][1]),
          (row + COORD_INITIAL_OFFSET[2][0], col + COORD_INITIAL_OFFSET[2][1]),
          (row + COORD_INITIAL_OFFSET[3][0], col + COORD_INITIAL_OFFSET[3][1]),
        ]

        coords[0] = (coords[0][0], coords[0][1] + i)
        coords[1] = (coords[1][0] + i, coords[1][1])
        coords[2] = (coords[2][0] - i, coords[2][1])
        coords[3] = (coords[3][0], coords[3][1] - i)

        # coords = array of 4 points which are translated
        if isValidSquare(coords):
          squares += 1

  return squares


total = 0
for i in range(2, len(data[0]) + 1):
  total += search(i)

print(total)