# Top k frequent elements, with k = 3

with open('data.txt','r') as file:
  id_map = {}
  fileLength = 0
  for line in file:
    num = int(line)
    id_map[num] = 1 + id_map.get(num, 0)
    fileLength += 1

  freq = [[] for i in range(fileLength)]

  for num, count in id_map.items():
    freq[count].append(num)

  res, k = 1, 3

  # PART I
  # for i in range(len(freq) - 1, -1, -1):
  #   if k == 0:
  #     break

  #   for n in freq[i]:
  #     res *= n
  #     k -= 1
  #     if k == 0:
  #       print(res)
  #       break

  # PART II
  for i in range(len(freq)):
      if k == 0:
        break
  
      for n in freq[i]:
        res *= n
        k -= 1
        if k == 0:
          print(res)
          break