# Lambda Function in Python: Addition of Two Numbers

## 🎯 Aim
To write a Python program that defines a **lambda function** which takes two arguments `a` and `b`, and returns their sum.

## 🧠 Algorithm
1. Get two integer inputs from the user.
2. Use a **lambda function** to define a function `f` that returns `a + b`.
3. Call the function with the user inputs and print the result.

## 🧾 Program
from math import factorial

rows = int(input("Enter the number of rows: "))


for n in range(rows):

    for space in range(rows - n + 1):
        print(end=" ")
    for k in range(n + 1):
        val = factorial(n) // (factorial(k) * factorial(n - k))
        print(val, end=" ")
    print()

## Output
Enter the number of rows: 5

      1 
     1 1 
    1 2 1 
   1 3 3 1 
  1 4 6 4 1


## Result
Thus, the Python program to generate Pascal's Triangle up to the user-specified number of rows using nested loops and the combination formula was executed successfully, and the output was verified.
