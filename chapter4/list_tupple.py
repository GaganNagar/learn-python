# #jese javascript me multiple values ko single variable me store karne k liye ham array use karte the same usi tarah python me list me hota h 

# list = ["apple", "mango", 5, 5.2, True, "banana"]

# print(list[1])  #Mango  value access through index

# #for change the list item
# list[1] = "papaya"
# print(list[1])


# l1 = [1,8,7,2,21,15] 
# # updates the list to [1,2,7,8,15,21]
# l1.sort() 
# print(l1)

# # updates the list to [15,21,2,7,8,1] 
# l1.reverse()
# print(l1)

# # adds 8 at the end of the list  
# l1.append(8)
# print(l1)

# # This will add 8 at 3 index 
# l1.insert(3,8) 
# print(l1)

# # Will delete element at index 2 and return its value. 
# l1.pop(2) 
# print(l1)

# # Will remove 21 from the lis
# l1.remove(21) 
# print(l1)

#tupple bhi list jesa hota h isme value () me store hoti h or ye immutable hota h isme bnne k bad ham value change nhi kr skte
a = (1,2,3,3, True, "Gagan")
print(type(a))  # tupple

no = a.count(3)  #2 kyuki 3 tupple me 2 bar hai
print(no)

idx = a.index(3) # 2  kyuki ise pehle hi 3 mila vhi index return kr diya
print(idx)

b = (2,3,4,4)

concatinatedTupple = a + b
print(concatinatedTupple)

#for print length of b tupple
print(len(b))

#for print sliced tupple

sliced = b[0:2]
print(sliced)


#unpacked mtlb detructure karna  mtlb alg alg variables me unpacke karna 
x, y, z = b