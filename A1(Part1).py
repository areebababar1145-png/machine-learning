#Question 1:
#Write a program that converts a temperature from Celsius to Fahrenheit. (Formula: Fahrenheit =
#(Celsius * 9/5) + 32)
celsius=int(input("enter the the tempertrure"))
fahrenheit=(celsius *9/5)+32

print("the temperture in fahrenheit",fahrenheit)
#Question 2:
#Calculate Area of a Rectangle
lenght=int(input("enter the lenght for the rectangle"))
width=int(input("enter the width "))
area=lenght*width
print("the area of the traiangle ",area)
#Calculate Compound Interest
#Use the formula:
#CI = P * (1 + R/100)**T - P
#Where P = principal, R = rate, T = time
p=int(input("enter the principal"))
r=int(input("enter the rate"))
t=int(input("enterthe time"))
Compoundinterest=p*(1+r/100)**t-p
print("the compound interest is ",Compoundinterest)
#Question 4:
#Perimeter of a Rectangle - 
# Take length and width as input and 
# calculate the perimeter
lenght=int(input("enter the the lenght"))
width=int(input("enter the width"))
perimeter=2*(lenght+width)
print("the perimetre is",perimeter)
#Question 5:
#Average of Three Numbers - 
# Input three numbers and print their average
number1=int(input("enter the number1"))
number2=int(input("enter the number2"))
number3=int(input("enter the the number3"))
average=(number1+number2+number3)/3
print("the average is" ,average)
#Question 6:
#Square and Cube of a Number -
#  Ask the user for a number and 
# display its square and cube
no1=int(input("enter the the number"))
square=no1*no1
print("the square of the number",square)
cube=no1*no1*no1
print("the number in cube",cube)

#Distribute Items Equally - You have n candies and k students.
#Write a program to find:
#how many candies each student gets
#how many are left
n=int(input("enter the no of the candies"))
k=int(input("enter the students"))
if k==0:
    print("the student can be zerp ")
else:
    receive=n//k
    print("the get candies by the the students",receive)
    left=n%k
    print("the left candies are",left)
    #Question 8:
#Calculate Profit or Loss
#Input cost price and selling price. Display either:
#Profit and amount, or
#Loss and amount, or
#No Profit No Loss 
cp=int(input("enter the cost price"))
sp=int(input("enter the selling price"))
if sp>cp:
    profit=sp-cp
    print("the profit",profit)
elif sp<cp:   
    loss=cp-sp
    print("the loss ",loss)
else:
    print("there is no loss or no profit")     
#Question 9:
#Total Marks and Percentage
#Input marks of 5 subjects. Print:
# Total marks
# Percentage
# Average
subj1=int(input("enter the marks of subject1"))
subj2=int(input("enter the subject2"))
subj3=int(input("enter the subject3 marks"))
subj4=int(input("enter the marks of subject4"))
subj5=int(input("enter the subject5 of"))
totalmarks=subj1+subj2+subj3+subj4+subj5
print("the total marks are",totalmarks)
percentage=totalmarks*100
print("the percentage of the subject",percentage)
average=totalmarks/5
print("the average of the five subject are",average)
#Question 10:
#Salary Calculator
#Input basic salary. Calculate:
# HRA = 20% of basic
# DA = 15% of basic
# Total Salary = Basic + HRA + DA
basicsalary=int(input("enter the basic salary"))
hra=(basicsalary/100)*20
da=(basicsalary/100)*15
totalsalary=basicsalary+hra+da
print("the hrd is",hra)
print("the da is",da)
print("the total salary ",totalsalary)
#Question 11:
#Age in Months and Days
#Input your age in years. Calculate and print age in:
# Months
# Days (approximat)
age=int(input("enter the age  in the year "))
month=age*12
print("the age in the month is",month)
days=age*365
print("the age in  the days are",days)
# Question 12:
#Currency Converter (USD to PKR)
#Input amount in USD. Convert using a fixed exchange rate.
usd=int(input("enter the the currency in usd"))
exchangerate= 275 
pkr=usd*exchangerate
print("the currenccy is converted in pkr",pkr) 
#Question 13:
#Sum
#Sum of First N Natural Numbers
#Input a number n, calculate sum of first n natural
n=int(input("enter the number"))
sum=n*(n+1)/2
print("the sum of n natural number",sum)
#Question 14:
#Percentage of Correct Answers
#Input total questions and correct answers, 
# and calculate the percentage score
question=int(input("enter the the total correct question"))
correct= int(input("enter the the correct question"))
percentage=(correct/question)*100
print("the the percentage of score is",percentage)
#Question 15:
#Speed, Distance, and Time
#Input distance and time, and calculate speed.
distance=int(input("enter the distance"))
time=int(input("enter the the time in seconds"))
speed=distance/time
print("the speed is",speed)
#Question 16:
#Calculate Body Mass Index (BMI)
#Input weight (kg) and height (m), then calculate:
#BMI = weight / (height ** 2)
weight=int(input("enter the weight in kg"))
height=int(input("enter the height in m"))
bmi=weight/(height**2)
print("the bmi is",bmi)
#Question 17:
#Convert Minutes to Hours and Minutes
#Input number of minutes and convert to hours and remaining minutes.
#Example: 130 minutes → 2 hours 10 minutes
number=int(input("enter the the  number of mintus "))
hour= number//60
print("the number in hour are",hour)
minutes=number%60
print("the number remaining mintues",minutes)



