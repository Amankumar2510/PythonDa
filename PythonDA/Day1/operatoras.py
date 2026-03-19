a=25
b=6
#Arithmetic operators

print(a+b)  #Addittion
print(a-b)  #Subtraction
print(a*b)  #Multiplication
print(a/b)  #Division
print(a%b)  #Modulus
print(a**b) #Exponentiation
print(a//b) #Floor Division

#comparison operators

print(a==b) #Equal to
print(a!=b) #Not Equal to   
print(a>b)  #Greater than
print(a<b)  #Less than
print(a>=b) #Greater than or equal to
print(a<=b) #Less than or equal to

#Logical operators

print(a and b) #Logical AND
print(a or b)  #Logical OR
print(not a)   #Logical NOT

#Bitwise operators

print(a & b)  #Bitwise AND
print(a | b)  #Bitwise OR
print(a ^ b)  #Bitwise XOR
print(~a)     #Bitwise NOT  
print(a << 2) #Bitwise Left Shift
print(a >> 2) #Bitwise Right Shift

#Assignment operators

a += 5  #a = a + 5
print(a)
a -= 3  #a = a - 3
print(a)
a *= 2  #a = a * 2
print(a)
a /= 4  #a = a / 4
print(a)
a %= 3  #a = a % 3
print(a)
a **= 2 #a = a ** 2
print(a)
a //= 2 #a = a //rat 2
print(a)

#membership operators
my_list = [1, 2, 3, 4, 5]
print(3 in my_list)  #True
print(6 in my_list)  #False
print(3 not in my_list)  #False
print(6 not in my_list)  #True


#Identity operators
x = 10
y = 10
print(x is y)  #True
print(x is not y)  #False



a=10
b=4
print(a&b) #Bitwise AND
print(a|b) #Bitwise OR
print(a^b) #Bitwise XOR
print(~a) #Bitwise NOT