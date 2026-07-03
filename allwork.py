"""username = input("enter your name")
print("name ==>",username)
age = input("enter your age")
print("Age ==>",age)
city = input("enter your city")
print("City ==>",city)
course = input("which course are u studing")
print("course ==>",course)
total_marks = int(input("enter your total marks"))
print(total_marks)
obtain_marks = int(input("obtain marks"))
print(obtain_marks)
percentage = (obtain_marks / total_marks * 100)
print("percentage ==>",percentage)"""


"""#Question 2 — Username Generator 
name = input("enter your first name ")
lastname= input ("enter your last name ")
birthyear = input("enter your birthyear")
fullname = name + " " + lastname
print("username =",fullname)
fullname.lower()
print("len =",len(fullname))
print("first character=",fullname[0])
print("last character =",fullname[-1])"""




"""#Question 3 — Smart Calculator
num1 = int(input("enter your first number"))
num2 = int(input("enter your second number"))
answer = (num1 + num2)
sub = num1 - num2
multi = (num1 * num2)
div = (num1 / num2)
modulus = (num1 % num2)
power = (num1 ** num2)
print("Addition ==>", answer)
print("Subraction ==>", sub)
print("Multiplication ==>", multi)
print("Divission ==>", div)
print("Modulus ==>", modulus)
print("Power==>", power)"""




"""#Question 4 — String Analyzer
sent = input("enter the sentence ")
up = sent.upper()
low = sent.lower()
capi = sent.capitalize()
count = sent.count("a")
sent.replace(sent ,"welcom")
print("Uppercase =", up)
print("Lowercase =", low)
print("Count of a =", count)
print(sent[:-1])"""



"""#Question 5 — Email Checker System
mail = input ("enter your email")
co = mail.endswith("@gmail.com")
username = mail.split("@")[0]
print("vaid mail = ",co)
print("username =", username)
print(len(mail))"""



"""#Question 6 — Shopping Bill Generator
name = input("product name")
price = int(input("enter the price"))
quantity = int(input("enter the quantity"))
dic = 10
print("product = ",name)
print("quantity = ",quantity)
print("totalbill = ",price * quantity)
print("discount = ", 10 / 100 * price)"""





'''#Question 7 — Mini Bio Data Card
name = input("enter your name")
age = input("enter your age")
city = input("enter your city")
course = input("enter your course")
print("\n\t====BIO DATA CARD====")
print("NAME =", name)
print("AGE =", age)
print("CITY =", city)
print("COURSE =", course)'''



"""#Question 8 — Password Strength Checker
pas = input("enter password ")
pas.find("@")
print("password lenght :",len(pas))
print("contains @ :",pas.find("@"))
print("first 3 characters :",pas[:3])
print("last 3 characters :",pas[-4:-1])"""





'''#Question 9 — Movie Ticket System
name = input("enter movie")
ticket = int(input("enter the price"))
quantity = int(input("enter the amount of people"))
total = ticket*quantity
print("MOVIE : ",name)
print("TICKETS :",ticket)
print("TOTAL AMOUNT :",total)'''






#Question 10 — Online Food Order System
name = input("CUSTOMER NAME")
food = input("ENTER FOOD ITEM")
price = int(input("ENTER THE PRICE"))
quantity = int(input("enter quantity"))
tottal = price*quantity
disc = 5
discount = 5/100 * tottal
print("COUSTUMER NAME :",name)
print("FOOD ITEM :",food)
print("QUANTITY :",quantity)
print("DILIVERY CHARGES : 20")
print("TOTALBILL :",discount)