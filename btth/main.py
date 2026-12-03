my_array = [2, 4, 8]

# truy cập phần tử mảng
print(my_array[2])
print(my_array[0])
print(my_array[len(my_array)-1])

# thêm phần tử vào mảng
my_array.insert(0, 10)
print(my_array)

my_array.append(12)
print(my_array)

my_array.insert(len(my_array), 15)
print(my_array)

middle = int(len(my_array)/2)
print(middle)

my_array.insert(middle, 20)
print(my_array)

position = int(input("Mời bạn nhập vào vị trí muốn thêm phần tử : "))
new_number = int(input("Mời bạn nhập phần tử muốn thêm mới : "))

my_array.insert(position, new_number)
print(my_array)
