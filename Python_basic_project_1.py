
# PYTHON BASIC PROJECT - 1

## WHILE LOOP


 # print number from 1 to 10

n = 10 
i = 1 
while (i <= 10):
    print(i, end = ' ')
    i += 1

print()

# Reverse

n = int(input('Enter a Number'))
rev = 0 
while ( n > 0):
    last_digit = n% 10
    rev = rev * 10 + last_digit
    n //= 10
print( rev)

print()

# check if a number is palindrome

n = int(input('Enter a Number'))
rev = 0 
temp = n 
while ( n > 0):
    last_digit = n% 10
    rev = rev * 10 + last_digit
    n //= 10
if ( rev == temp):
    print('Yes, its a palindrom number')
else:
    print('NOOOO')


print()

# take input until the user enters 0

n = int(input('Enter a Number = '))
while(n != 0):
    print('Your number is not 0')
    n = int(input('Enter a Number again = '))
print('Thank you')

print()

 

# print ODD number between two given numbers

num1 = int(input('Enter a Number = '))
num2 = int(input('Enter a Number = '))
if ( num1 % 2 == 0):
    num1 += 1
while(num1 <= num2):
    print( num1, end = ' ')
    num1 += 2

print()

# Table for given number

n = int(input('Enter a Number = '))
m = 1
while ( m <= 10):
    print(n, 'X', m, '=', n * m)
    m += 1


print()

# Print the sum of digits of a number using a while loop.

n = int(input('Enter a Number = '))
sum = 0 
while ( n >> 0):
    last_digit = n % 10
    sum += last_digit
    n //= 10
print('SUM =  ', sum)


print()


# Generate Fibonacci series using a while loop.

n = int(input('Enter N = '))
a = 0
b = 1
count = 0 
while( count < n):
    print(a, end = ' ')
    a, b = b , a+b
    count+= 1


print()

# Guessing game: keep asking the user to guess a number until correct.

number = 14052002
n = int(input('Enter The Number = '))

while n != number:
    n = int(input('Enter a Number again: '))

print('You are correct')


# IF–ELSE QUESTIONS

# 1. Write a program to check whether a number is positive, negative, or zero.

n = int(input('Enter a Number = '))
if ( n > 0):
    print('The Number is Positive')
elif(n < 0):
    print('The Number is Negative')
else:
    print('The Number is Zero')

# 2. Write a program to check if a number is even or odd.

n = int(input('Enter a Number = '))
if (n%2 == 0):
    print('The Number entered is Even')
else:
    print('The Number is ODD')

# Write a program to check whether a person is eligible to vote (age ≥ 18).

age = int(input('Enter Your Age = '))
if ( age < 18):
    print('You are a Minor and you can not vote')
else:
    print('You are eligible for Vote')

# Write a program to find the largest of two numbers.

a = int(input('Enter first number = '))
b = int(input('Enter second number = '))
if ( a > b):
    print(' The bigger number is = ', a)
else:
    print('The bigger number is = ', b)

# Write a program to check if a character is a vowel or consonant.

character = input('Enter a character = ')
if(character == 'a' or character == 'e' or character == 'i' or character == 'o' or character == 'u'):
    print('The character is vowel')
else:
    print('The character is consonant')

# Write a program to check whether a number is divisible by 5 and 11.

n = int(input('Enter a Number = '))
if ( n% 5 == 0 and n%11 == 0):
    print('Yes, the number can be divided by 5 and 11')
else:
    print('The Number is not divisible by 5 or 11')

# 7. Write a program to check if a given year is a leap year.

year = int(input("Enter a year: "))

if (year % 4 == 0):
    if (year % 100 == 0):
        if (year % 400 == 0):
            print("It is a leap year.")
        else:
            print("It is not a leap year.")
    else:
        print("It is a leap year.")
else:
    print("It is not a leap year.")

# NESTED IF–ELSE QUESTIONS

# Write a program to check whether a number is positive, negative, zero, and if positive, check if it
#is even or odd.

n = int(input('Enter a Number = '))
if(n > 0):
    if ( n% 2 == 0):
        print('The Number is postive and Even too')
    else:
        print('The Number is postive, however, is not even')
elif(n < 0):
    print('The Number is Negative')
else:
    print( ' The Number is 0')

# Write a program to input marks and print the grade (A/B/C/D/Fail).

# A = 90 to 100
# b = 70 to 89
# c = 50 to 69
# D = 35 to 49
# Fail = 0 to 34

number = int(input('Enter Your Numbers = '))
if ( number >= 90):
    print('Your Grade is A')
elif(number >=70):
    print('Your Grade is B')
elif(number >=50):
    print('Your Grade is C')
elif(number >=35):
    print('Your grade is D')
else:
    print('You are FAIL')

# Write a program to check if a person is Child/Teenager/Adult/Senior.

# child = 0 to 12
# teenager = 13 to 18
#adult = 18 to 50
#senior = 50+

age = int(input('Enter Your Age = '))
if( age <= 12):
    print('You are a Child')
elif(age <=18):
    print('You are a teenager')
elif(age <=50):
    print('You are an Adult')
else:
    print('You are a Senior')

# Write a program to input three numbers and print the largest.

num1 = int(input('Enter number1 = ' ))
num2 = int(input('Enter number2 = ' ))
num3 = int(input('Enter number3 = ' ))

if ( num1 > num2 and num1 > num3):
    print('The biggest number is = ', num1)
elif(num2 > num1 and num2 > num3):
    print('The biggest Number is = ', num2)
else:
    print('Teh biggest Number is = ', num3)


git init
git add .
git commit -m "Python Basic Project - 1