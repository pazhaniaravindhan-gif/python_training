matrix = []
while len(matrix) < 3:
  line = input().strip()
  if line:
    matrix.append([int(x) for x in line.split()])

for col in range(3):
  transposed_row = [matrix[row][col] for row in range(3)]
  print(*transposed_row)
