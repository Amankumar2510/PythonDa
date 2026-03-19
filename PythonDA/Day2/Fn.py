a="Aman kumar"    #strings
print(type(a))


B= [25,6,21]   #Lists
print(type(B))
print(B[1])
B.append(10)    #Adding an element to the list
print(B)
B.insert(3,45) #Inserting an element at a specific index
print(B)
B.remove(6)   #Removing an element from the list
print(B)
del B[2]   #Deleting an element from the list using index
print(B)

c=(1,2,3,4,5)  #Tuples
print(type(c))
print(c[4])
#c.remove(3)   #Tuples are immutable, so we cannot remove an element from a tuple

d={1:"Aman kumar", 2:"Sakshi Gupta", 3:"Raniganj"}   #Dictionary
print(type(d))
print(d[2])
print(d.keys())   #Getting all the keys in the dictionary

e={"Aman","Sakshi" ,"Raniganj",1,2,3}    #set
print(type(e))

