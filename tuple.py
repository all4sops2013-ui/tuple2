tuple1 = (12,14,17,18,19,20)# round brackests specify that it's a tuple

# list are mutable - this means we can change list items/vlaues
list1 = [34,89,29]
print(list1)
list1[1] = 100
print(list1)

# tuples are immutable - this means we can't change the tuple items/values,it makes tuples safer in comparison to lists

# work-arounds for changing a tuple

tuple2 = (200,300)
tuple3 = tuple1 + tuple2

print(tuple3)
print(tuple3[1:4])


tuple1 = (0,0,1,1,1,0,0,1)
bw = 0
gw = 0
for i in range(0,2):
    if i == 0:
        bw = bw + 1
    else:
        gw = gw + 1
if bw > gw:
    print("It's going to be a bad wheater outside today")
else:
    print("It's going to be a good wheater outside today")


    
# example

tuple1 = (12,45,78,90,46,100,200,100,90,80,900)
print(tuple1)

tuple2 = ('aa','bb','cc')
print(tuple2)

tuple3 = (24,)
print(type(tuple3))

t1 =(2,)
t3 = tuple1 + t1
print(t3)


# task1
# Write a program to perform the following operations:
# 1. Create a tuple with different datatypes 
# 2. Create another tuple of integers
# 3. Create a new tuple by adding 9 to the previous tuple 
# 4. Count the occurrences of an element in the tuple 
# 5. Perform slicing on the tuple

tuple1 = (34,'aa',45,'bb',2,True,2)
tuple2 = (12,34,45,67,89,90,100)
num = (9,)
tuple3 = tuple2 + num
print(tuple3)
print(tuple1.count(2))
print(tuple3[1:4])