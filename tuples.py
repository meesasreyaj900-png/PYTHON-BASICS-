# #tuple is a collection datatype,which is used to store the multiple values in a single variable.
# #tuple is a ordered ,immutable,and also allows the dublicate values and can store the mixed data types in values
# #immutable(we cannot change the value)

# #example:
# coordinate=("x","y")
# my_tuple=(10,20,30)
# print(my_tuple)
# print(type(my_tuple))

# #creating a empty tuple:
# #empty tuple
# Et=()

# #tuple with numbers:
# s=("a","b","c","d","e","f")
# #tuple with mixed data types
# m=(24,45,65,"a","b","c","d")
# #tuple with single element:
# a=10 #int
# print(type(a))
# b=[20] #"list"
# print(type(b))
# c=(30,) #tuple
# print(type(c))
# my_tuple=(10,20,30)
# print(my_tuple)

# #Accessing elements:
# #tuple uses index values to access an element
# A=(10,20,30,40)
# #i  0  1  2  3
# #-i -4 -3 -2 -1
# print(A[0])
# print(A[1])
# print(A[2])
# print(A[-4])
# print(A[-3])

#SLICING the tuple:
#Extracts part of the tuple using start index and end index  
#([start index:end index])
#Tuple only prints up
# A=(10,20,30,40)
#-i -4 -3 -2 -1
# print(A[1:3])
# print(A[:2])=l
# print(A[-3:-1])

#changing the values
#tuples are immutable, so we cannot change the values.
# A[1]=50
# print(A)

#append():
# A=(10,102,65,84,69,50)
# A.append(50)
# print(A)#IT DOESNOT PRINT BECAUSE IT NEITHER CHANGE NOR ADD

#length:
#max:
#min:
#sum:
#Concatenation
# a=(1,2,3,4,5)
# b=(98,26,765,57)
# t3=a+b
# print(t3)
# #repetation
# print(t3*3)

#searching 