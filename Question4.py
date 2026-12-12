from math import factorial

rows = int(input("Enter the number of rows: "))

for n in range(rows):
    for space in range(rows - n + 1):
        print(end=" ")
    for k in range(n + 1):
        val = factorial(n) // (factorial(k) * factorial(n - k))
        print(val, end=" ")
    print()

output:
Enter the number of rows: 5
      1 
     1 1 
    1 2 1 
   1 3 3 1 
  1 4 6 4 1
