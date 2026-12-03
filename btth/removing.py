my_array = [4, 9, 12, 15, 18, 21, 25, 30, 33, 36, 40, 42, 45]

# xóa đầu
my_array.pop(0)
print(my_array)

# xóa cuối cách 1
my_array.pop()
print(my_array)

# xóa cuối cách 2
my_array.pop(len(my_array)-1)
print(my_array)

# xóa cuối cách 3
my_array.remove(my_array[len(my_array)-1])
print(my_array)


# xóa giữa cách 1
my_array.pop(int(len(my_array)/2))
print(my_array)

# xóa giữa cách 2
my_array.remove(15)
print(my_array)

# xóa vị trí bất kì
position = int(input("Mời bạn nhập vào vị trí muốn xóa : "))
my_array.remove(my_array[position])
print(my_array)
