with open('data.txt','r') as file:
  sequence = ""
  for line in file:
    sequence += line.strip()

  numMap = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
  }

  startLetter = "r"
  res = 0

  for nextLetter in sequence:    
    res += (numMap[nextLetter] - numMap[startLetter] - 1) % 6 + 1
    startLetter = nextLetter

  print(res)
  