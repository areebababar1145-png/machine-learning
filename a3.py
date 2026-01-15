#----------list-----------
#This is a Python Program to find the largest number in a list. The program takes a list and prints
#the largest number in the list
list1=[34,67,89,23]
max_num=list1[0]
for i in list1:
    if i>max_num:
        max_num = i
print("the maximum number is ",max_num)
#The program takes a list and prints the largest number in the list. The program takes a list and
#prints the second largest number in the list.
list2=[23,34,45,67]
largest=list2[0]
for i in list2:
    if i>largest:
        largest = i
print("the largest number in the llist",largest)
list2.sort()
print("the second largest number is ",list2[-2])
#Python Program to Print Largest Even and Largest Odd Number in a List. The program takes in a
#list and prints the largest even and largest off number in it.
list3=[34,67,89,23,45]
largest_even= None
largest_odd =None
for i in list3:
    if i%2==0:
       if  largest_even is None or i> largest_even :
         largest_even =i    
    else:
        if largest_odd is None or  i>largest_odd :
            largest_odd=i
print("the largest odd number is ",largest_odd)
print("the largest even is ",largest_even) 
      # Python Program to Find Average of a List. The program takes the elements of the list one by one
#and displays the average of the elements of the list.    
list4=[67,89,45,34]
total = 0
for i in list4:
    total += i
print("the total elenment of the list is ",total)  
average=total/len(list4)
print("the average of the list is",average)      
#Python Program to Count Occurrences of Element in List. The program takes a number and
#searches the number of times the particular number occurs in a list. 
list5=[2,2,4,6,7,8,3,4,2,]
print(list5.count(2))
#Python Program to Remove Duplicates from a List. The program takes a lists and removes the
#duplicate items from the list.
a=[2,3,4,5,2,4]
b= list(set(a))
print("list without duplicates",b)
#Python Program to Find the Number Occurring Odd Number of Times in a List. A list is given in
#which all elements except one element occurs an even number of times. The problem is to find
#the element that occurs an odd number of times.
b=[2,2,2,3,3,4,4,4,4]
for i in b:
    count= b.count(i)
    if count%2!=0:
        print("the odd occurance of the elnemnt",i) 
        break       
    #Python Program to Find the Union of Two Lists. The program takes two lists and finds the unions
#of the two lists.
list6=[1,2,3,4,5]
list7=[2,3,8,4,9]
union=list(set(list6)| set(list7))
print("the union of the two list are",union)
#Python Program to Swap the First and Last Element in a List. Python Program to Swap the First
#and Last Element in a List
list9=[12,34,56,67,89]
temp=list9[0]
list9[0]=list9[-1]
list9[-1]= temp
print(list9)
#Python Program to Return the Length of the Longest Word from the List of Words. The program
#takes a list of words and returns the word with the longest length.
c=["apple","areeba","cherry","ink"]
logest_word=None
max_length=0
for word in c:
    if len(word)>max_length:
        max_length=len(word)
        logest_word=word
        
print("the longest word is ",logest_word) 
print("the length of largest word",max_length)     
#Python Program to Generate Random Numbers from 1 to 20 and Append Them to the List. The
#program takes in the number of elements and generates random numbers from 1 to 20 and
#appends them to the list.
import random

number = int(input("Enter the number of random values: "))
my_list = []

for i in range(number):
    rand_num = random.randint(1, 20)   
    my_list.append(rand_num)           

print("Generated random numbers:", my_list)
#-----------------dictionary----------------
#Python Program to Check if a Key Exists in a Dictionary or Not[This is a Python Program to check
#if a given key exists in a dictionary or not.]
dict1={
    "john":123,
    "ali":345,
    "ria":1122
}
user=input("enter the key to check in the dict")
if user in dict1:
 print("the key is present",dict1[user])
else:
    print("the key not exit ")
#Python Program to Add a Key-Value Pair to the Dictionary. The program takes a key-value pair
#and adds it to the dictionary.
dict2={
    "apple":112,
     "kiwi":234
}
keyvalue=input("enter the key to enter in the dict2")
value=input("enter the value of the key")
dict2[keyvalue] =value
print(dict2)
#Python Program to Find the Sum of All the Items in a Dictionary The program takes a dictionary
#and prints the sum of all the items in the dictionary.
dict4={
    "ria":56,
    "mia":45,
    "snam":88
}
total=0
for value in dict4.values():
    total +=value
print("the sum of all the items in dict",total)
#Python Program to Multiply All the Items in a Dictionary. The program takes a dictionary and
#prints the sum of all the items in the dictionary. 
dict5={
    "maham":55,
    "sna":47,
    "mehwish":23
}
result=1
for value in dict5.values():
    result*=value
print("the sum after all the items are mulitiple",result)
#Python Program to Create Dictionary that Contains Number. The program takes a number from
#the user and generates a dictionary that contains numbers (between 1 and n) in the form
#(x,x*x).
n = int(input("enter the number: "))
dict8 = {}
for i in range(1, n+1):
    dict8[i] = i * i
print("The numbers are:", dict8)
# Python Program to Concatenate Two Dictionaries. The program takes two dictionaries and
#concatenates them into one dictionary.
dict9={
    "mango":45,
    "banana":34
}
dict10={
    "shoe":23,
    "pen":12
}
dict9.update(dict10)
print("concatenate dictionary",dict9)

#-----------String-------------
def is_pangram(sentence):
    sentence=sentence.lower()
    for ch in "abcdefghijklmnopqrstuvwxyz":
        if ch not in sentence:
            return False
    return True
 
sentence=input("enter a sentence")
if is_pangram(sentence):
    print("the sentence is pangram")
else:
    print("the sentence is no the pangram ")       
#Python Program to Replace Every Blank Space with Hyphen in a String[The program takes a
#string and replaces every blank space with a hyphen.]
st=input("enter the string :")
new_string=st.replace("","-")
print("the new string is ",new_string)
#This is a Python Program to display which letters are in the two strings but not in both.
string1 = "hello world"
string2 = "areeba"
set1 = set(string1)
set2 = set(string2)
result = set1.symmetric_difference(set2)
print("Letters in the two strings but not in both:", result)
#Python Program to Find the Larger String without using Built-in Functions[The program takes in
#two strings and display the larger string without using built-in function.]
str3= "areeba"
str4="ayesha"
counter=0
for ch in str3:
    counter+=1
counter1=0
for ch in str4:
    counter1+=1
if counter > counter1:
    print("the str3 have the highest lenght",str3)
elif counter1 > counter:
    print("the string with the highest length ",str4)
else:
    print("the both string have equal lenghth")
  #Python Program to Count Number of Uppercase and Lowercase Letters in a String[The program
#takes a string and counts the number of lowercase letters and uppercase letters in the string.]  
n=input("enter the string you want letter of:")
upper=0
lower=0
for ch in n:
    if ch.isupper():
        upper+=1
    elif ch.islower():
        lower+=1
print("number of the upper letter are",upper)
print("number of the lower case lettter are ",lower)     
#Python Program to Check if Two Strings are Anagram. [An anagram in Python is a pair of strings
#that have the same characters, but in a different order. It involves rearranging the letters of one
#string to form the other.]   
string1=input("enter the the string1:")
string2=input("enter the string 2:")
str1=0
str2=0
for char in string1:
    str1+=1
for char in string2:
    str2+=1
if str1 ==str2:
    if sorted(string1)==sorted(string2):
        print("both are anargram")
    else:
        print("both string are not anargram")
else:
    print("having different lenghth not anargram")   
# Python Program to Check if the Substring is Present in the Given String. [The program takes a
#string and checks if a substring is present in the given string.]     
name="areeba"
substring="ee"
if substring in name:
    print("present the substring")
else:
    print("not persent")
#Python Program to Print All Permutations of a String in Lexicographic Order without Recursion.
#The problem is the display all permutations of a string in lexicographic or dictionary order.
def permutation(s):
    s = list(s)  

    i = len(s) - 2
    while i >= 0 and s[i] >= s[i + 1]:
        i -= 1

    if i == -1:
        return None

    j = len(s) - 1
    while s[j] <= s[i]:
        j -= 1

    s[i], s[j] = s[j], s[i]

    s[i + 1:] = reversed(s[i + 1:])

    return "".join(s)


string = input("Enter a string: ")

string = "".join(sorted(string))
print(string)

while True:
    string = permutation(string)
    if string is None:
        break
    print(string)
#Python Program to Calculate the Length of a String Without using Library Functions.[ The
#program takes a string and calculates the length of the string without using library functions.
string1=input("enter the the string1:")
str1=0
for char in string1:
    str1+=1
print("the lenghth of string ",str1)    
#Python Program to Create a New String Made up of First and Last 2 Characters. The program
#takes a string and forms a new string made of the first 2 characters and last 2 characters from a
#given string.
string5="areeba"
string=string5[0:2]
string1=string5[-2:]
final=string+string1
print(final)
#---------math operation-----------
#Python Program to Find the Area of a Triangle[The program takes three sides of a triangle and
#prints the area formed by all three sides.]
base=float(input("enter the base of the triangle:"))
height=float(input("enter the height of the traiangle"))
area=0.5*base*height
print(area)
#Python Program to Find Quotient and Remainder of Two Numbers[The program takes two
#numbers and prints the quotient and remainder.]
a=4
b=2
quotient=a//b
remainder=a%b
print(quotient)
print(remainder)
#Python Program to Print an Identity Matrix [The program takes a number n and prints an
#identity matrix of the desired size.]
n=int(input("enter the size of the matrix"))
for i in range(n):
    for j in range(n):
        if i==j:
            print(1,end="")
        else:
            print(0,end="")
    print()
#Python Program to Find the LCM of Two Numbers [The program takes two numbers and prints
#the LCM of two numbers.]
import math
no1=int(input("enter the first number"))
no2=int(input("enter the no2"))
lcm = (a * b) // math.gcd(a, b)
print(lcm)
#ython Program to Find the Sum of Natural Numbers. [Write a program that takes the number
#f terms and calculates the sum of the first N natural numbers.]
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
sum1 = 0
for i in range(1, num1//2 + 1):
    if num1 % i == 0:
        sum1 = sum1 + i
sum2 = 0
for j in range(1, num2//2 + 1):
    if num2 % j == 0:
        sum2 = sum2 +j
if sum1 == num2 and sum2 == num1:
    print("They are amicable")
else:
    print("They are not amicable")
#ython Program to Find All Perfect Squares in the Given Range.[ The program takes a range and
#reates a list of all numbers in the range which are perfect squares and the sum of the digits is
#ess than 10.] To find perfect squares within a range, identify the smallest and largest integers
#hose squares fall within that range, then list the squares of those i
# Find perfect squares in a range with digit sum < 10 (math method)

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

result = [] 
for number in range(start, end + 1):   
    root = int(number ** 0.5)          
    if root * root == number:         
        n = number
        digit_sum = 0
        while n > 0:
            digit = n % 10            
            digit_sum = digit_sum + digit
            n = n // 10              
        if digit_sum < 10:            
            result.append(number)

print("Perfect squares are:", result)
#ython Program to Check Armstrong Number
#rmstrong Number in Python: Armstrong Number is an integer such that the sum of the cubes
#f its digits is equal to the number itself. Armstrong numbers are 0, 1, 153, 370, 371, 407, etc.
#ormula to calculate Armstrong Number:
#xyz = pow(w,n) + pow(x,n) + pow(y,n) + pow(z,n)
num = int(input("Enter the number: "))  
original = num                            
n = len(str(num))                        
sumpower = 0                              
while num > 0:
    digit = num % 10                     
    sumpower = sumpower + digit ** n      
    num = num // 10                       
if sumpower == original:
    print("The number is an Armstrong number")
else:
    print("The number is not an Armstrong number")
#Python Program to Create a List of Tuples with the First Element as the Number and Second
#lement as the Square of the Number. The program takes a range and creates a list of tuples
#ithin that range with the first element as the number and the second element as the square of
#he number.
starno=int(input("enter the the startingnumber"))
endno=int(input("enter the ending no of the list"))
result=[]
for i in range(starno,endno+1):
    result.append((i,i*i))
print("List of the tuples with their square:", result)
#Python Program to Remove All Tuples in a List Outside the Given Range. The program removes
#ll tuples in a list of tuples with the USN outside the given range.
#roblem 
list5 = [("uni",10), ("uni",38), ("uni",56), ("uni",67)]
low = int(input("Enter lower roll number: "))
high = int(input("Enter upper roll number: "))
filtered = [t for t in list5 if low <= t[1] <= high]
print("Tuples filtered in range:", filtered)
