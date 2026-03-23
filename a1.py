#create a tuple with different data types
tuplex = ("tuple", False, 3.2, 1)
print(tuplex)

#creat a tuple
tuplex = (4, 6, 2, 8, 3, 1)
print(tuplex)
#tuples are immutable so you can not add new elements 
#using merge of tuples with the + opperator you can add an eleement and it will creat a new tuple
tuplex = tuplex + (9,)
print(tuplex)

#counts the number of occourrences of item 50 from a tuple
tuple1 = (50, 10, 60, 70, 50)
print(tuple1.count(50))
