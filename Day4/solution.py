# PART I
# with open("data.txt") as file:
#   data = file.read().splitlines()

# def getDistinctPosMap(line):
#   posToCharMap = {} # position -> character in that position
#   seen = set()
#   for i in range(len(line)):
#     if line[i].isalpha():
#       posToCharMap[i] = line[i]
#       seen.add(line[i])
    
#   return posToCharMap, len(seen)

# res = 0

# for l in data:
#   posToCharMap, distinctChars = getDistinctPosMap(l)

#   # If there's 0 or 1 instructions, we only need to send 1 instruction to the printer
#   if distinctChars <= 1:
#     res += 1
#   else:
#     # Possible lengths of string
#     print(posToCharMap, distinctChars, l)
#     # answer is between 8070 and 8293
#     for i in range(distinctChars, len(l) + 1):
#       valid = True
#       for pos, char in posToCharMap.items():
#         newPos = pos + i
#         while newPos < len(l):
#           candidatePos = posToCharMap.get(newPos)

#           # If space is already filled and the same as the current character
#           if candidatePos and candidatePos != char:
#             valid = False
#             break

#           newPos += i

#         if not valid:
#           break

#       if valid:
#         res += i
#         break

# print(res)

# PART II
data = "".join(open("data.txt").read().splitlines())

def getDistinctPosMap(line):
  posToCharMap = {} # position -> character in that position
  seen = set()
  for i in range(len(line)):
    if line[i].isalpha():
      posToCharMap[i] = line[i]
      seen.add(line[i])
    
  return posToCharMap, len(seen)

res = 0

posToCharMap, distinctChars = getDistinctPosMap(data)

# If there's 0 or 1 instructions, we only need to send 1 instruction to the printer
if distinctChars <= 1:
  res += 1
else:
  for i in range(distinctChars, len(data) + 1):
    valid = True
    for pos, char in posToCharMap.items():
      newPos = pos + i
      while newPos < len(data):
        candidatePos = posToCharMap.get(newPos)

        # If space is already filled and the same as the current character
        if candidatePos and candidatePos != char:
          valid = False
          break

        newPos += i

      if not valid:
        break

    if valid:
      res += i
      break

print(res)