with open("data.txt") as file:
  data = file.read().splitlines()

def search(n) -> int:
  # coords are (currRow, currCol), (currRow, currCol + n - 1), (currRow + n - 1, currCol) and (currRow + n - 1, currCol + n - 1)
  COORDS_TO_ADD = [(0, 0), (0, n - 1), (n - 1, 0), (n - 1, n - 1)]
  squares = 0

  for row in range(0, 141 - n + 1):
    for col in range(0, 141 - n + 1):
      isValidSquare = True
      for r, c in COORDS_TO_ADD:
        checkRow, checkCol = row + r, col + c
        if data[checkRow][checkCol] != "#":
          isValidSquare = False
          break

      if isValidSquare:
        squares += 1

  return squares


total = 0
for i in range(2, len(data[0]) + 1):
  total += search(i)

print(total)

