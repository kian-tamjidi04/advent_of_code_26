from collections import deque
import itertools

with open("data.txt") as file:
  data = [s[1:-1] for s in file.read().split()]

# PART I
# def apply(operation, value):
#   if "*" in operation:
#     value = str(int(value) * int(operation[1]))
#   elif "/" in operation:
#     value = str(int(value) // int(operation[1]))
#   elif "-" in operation:
#     fromVal, toVal = operation[0], operation[3]
#     newValue = ""
#     for x in value:
#       if x == fromVal:
#         newValue += toVal
#       else:
#         newValue += x
#     value = newValue
#   elif operation == "oct":
#     value = str(oct(int(value)))[2:]
#   elif operation == "bksp":
#     if len(value) == 1:
#       value = "0"
#     else:
#       value = value[:-1]
#   else:
#     if value == "0":
#       value = operation
#     else:
#       value += operation

#   return value

# def calculate(ops):
#   calculateSeen = set()

#   # Only apply 1 operation
#   for op in ops:
#     calculateSeen.add(int(apply(op, "0")))

#   # Apply 2 operations (including repeats)
#   for [first, second] in list(itertools.product(ops, repeat=2)):
#     comboRes = "0"
#     comboRes = apply(first, comboRes)
#     comboRes = apply(second, comboRes)
#     calculateSeen.add(int(comboRes))

#   # Apply 3 operations (including repeats)
#   for [first, second, third] in list(itertools.product(ops, repeat=3)):
#     comboRes = "0"
#     comboRes = apply(first, comboRes)
#     comboRes = apply(second, comboRes)
#     comboRes = apply(third, comboRes)
#     calculateSeen.add(int(comboRes))

#   return calculateSeen

# res = 0
# seen = set()

# # Consider all 3 operation groupings
# for i in range(len(data) - 2):
#   for j in range(i + 1, len(data) - 1):
#     for k in range(j + 1, len(data)):
#       ops = [data[i], data[j], data[k]]
#       values = calculate(ops)
#       for v in values:
#         seen.add(v)

# print(sum(seen))

# PART II
def apply(operation, value):
  if "*" in operation:
    value = str(int(value) * int(operation[1]))
  elif "/" in operation:
    value = str(int(value) // int(operation[1]))
  elif "-" in operation:
    fromVal, toVal = operation[0], operation[3]
    newValue = ""
    for x in value:
      if x == fromVal:
        newValue += toVal
      else:
        newValue += x
    value = newValue
  elif operation == "oct":
    value = str(oct(int(value)))[2:]
  elif operation == "bksp":
    if len(value) == 1:
      value = "0"
    else:
      value = value[:-1]
  else:
    if value == "0":
      value = operation
    else:
      value += operation

  return value

seen = set()

val = "0"
q = deque()
q.append(val)

while q:
  val = q.popleft()
  for op in data:
    newVal = apply(op, val)
    if newVal not in seen and len(newVal) <= 4:
      seen.add(newVal)
      q.append(newVal)

res = 0
for v in seen:
  res += int(v)

print(res)