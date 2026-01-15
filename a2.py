# Reverse a list in Python
list=[10,20,30]
print(list[: :-1])
# Turn every item of a list into its square
list=[2,3,4,1,5]
for i in range(len(list)):
    list[i]=list[i]* list[i]
print(list)
# Remove empty strings from the list of strings
list1=["apple","mangoes","kiwi","melon"]
list1.remove("apple")
print(list1)
# Add new item to list after a specified item
list11=[1,2,3,4]
list11.append(40)
print(list11)
# Replace list’s item with new value if found
list1=["apple","mangoes","melon"]
list1[list1.index("melon")] ="banana"
print(list1)
#Dictionary Manipulation 
# Check if a value exists in a dictionary
dict1 = {
    "ali": 123,
    "ayesha": 456,
    "aima": 156
}

value_check = 4897  

if value_check in dict1.values():
    print("The value exists:", value_check)
else:
    print("The value does not exist:", value_check)
#Get the key of a minimum value from the following dictionary

dict1 = {
    "ali": 123,
    "esha": 456,
    "ai": 156
}
print(min(dict1.values()))
#Delete a list of keys from a dictionary
dct1={
    "ayesha":123,
    "moon":126,
    "ali":34,
    "amna":45
}
keys_for_delection=["ayesha","amna"]
for keys in keys_for_delection:
    if keys in dct1:
        del dct1[keys]
print(dct1)        
#-------- string manipulation----------
#Write a program to create a new string made of an input string’s first,
#middle and last character.
string1=input("enter the string")
first=string1[0]
last=string1[-1]
middle=string1[len(string1)//2]
newstring=first+last+middle
print("the new string is:",newstring)
#Write a program to count occurrences of all characters within a string
string2 = input("Enter the string: ")
dict1 = {}

for i in string2:
    if i in dict1:
        dict1[i] += 1
    else:
        dict1[i] = 1

print("Character counts:", dict1)
#Reverse a given string
str3="maham"
reverse=str3[::-1]
print(reverse)
#Split a string on hyphens
str1 = "areeba-babar"
str2 = str1.split("-")
print(str2)
#Remove special symbols / punctuation from a string
text=input("enter the a sttring")
result=""
for ch in text:
    if ch.isalnum() or ch =="":
        result +=ch
print("cleared string",result)
# ---------tuple----------------
# Reverse the tuple
t1=(10,20,30)
reverse=t1[::-1]
print(reverse)
# 2. Access value 20 from the tuple
t2=(10,20,30,40)
value=t2[1]
print("accessed value of ",value)
#. Swap two tuples
a=(2,3,4)
b=(1,2,3)
a, b = b, a  
print("After swap: a =", a, ", b =", b)
#------loop----------
#Print first 10 natural numbers using while
i=1
while i<=10:
    print(i)
    i +=1
#Print even numbers till input number
n=int(input("enter the a number"))
for i in range(i,n+1):
    if i%2 ==0:
        print(i)
#Print odd numbers till input number
n = int(input("Enter a number: "))
for i in range(1, n+1):
    if i % 2 != 0:
        print(i)
#Prime Numbers Program
n = int(input("Enter a number: "))
for i in range(2,n+1):
    for j in range(2,i):
        if i%j ==0:
            break
        else:
            print(i)
#Multiplication table of a given number
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n*i)
