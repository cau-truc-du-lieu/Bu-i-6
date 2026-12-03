my_array = [6, 14, 21, 35, 40]

# sửa phần tử trong mảng
my_array[0] = 50
print(my_array)

my_array[len(my_array)-1] = 99
print(my_array)

my_array[int(len(my_array)/2)] = 27
print(my_array)

position = int(input("Mời bạn nhập vào vị trí muốn sửa phần tử : "))
new_number = int(input("Mời bạn nhập phần tử muốn sửa  : "))

my_array[position] = new_number
print(my_array)
