word = "cnksbfmp"
start, length = 1315, 16

i = 0
while len(word) < start + length:
  toAdd = word[i:i+i+1][::-1]
  word += toAdd
  i += 1

print(word[start-1:start+length-1])
