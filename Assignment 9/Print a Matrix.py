row_size ,col_size = map(int,input().split())
two_d_list=[]
for row in range(0,row_size):
  one_d_list=list(map(int,input().split()))
  two_d_list.append(one_d_list)
for row in two_d_list:
  print(*row)
