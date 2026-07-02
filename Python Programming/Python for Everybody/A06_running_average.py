"""
Write a program that repeatedly prompts a user for numbers until the user enters "done".
Once "done" is entered, print out the total, count, and average of the numbers.
If the user enters anything other than a number, detect their mistake using try and except,
print an error message ("Invalid input"), and skip to the next number. 
"""

total = 0
count = 0
while True:
      num = input("Enter a number : ")
      if num == "done":
         break
      else:
         try:
            num = float(num)
            count += 1
            total = total + num
         except:
            print("Invalid input")

if  count > 0:
    average = total / count
    print(total, count, average)