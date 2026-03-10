row1=[1,1,1]
row2=[1,1,1]
row3=[1,1,1]
matrix = [row1,row2,row3]
print(f"{row1}\n{row2}\n{row3}")
pos = input("Enter the position where u wanted to hide money:")
r_num = int(pos[0])
c_num = int(pos[1])
r_selected = matrix[r_num-1]
r_selected[c_num-1] = 'x'
print(f"{row1}\n{row2}\n{row3}")
