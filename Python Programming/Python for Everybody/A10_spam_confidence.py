# Write a program that prompts for a file name, then opens that file and reads through the file,
# looking for lines of the form: X-DSPAM-Confidence:    0.8475
# Count these lines and extract the floating point values from each of the lines and compute the average,
# of those values and produce an output as shown below. Do not use the sum() function or a variable named
# sum in your solution.
# You can download the sample data at http://www.py4e.com/code3/mbox-short.txt when you are testing below
# enter mbox-short.txt as the file name.

# Desired Output
# Average spam confidence: 0.7507185185185187
import re
file_name = input("Enter the file name: ")
file_handle = open(file_name)
count = 0
total = 0
for line in file_handle:
    if line.startswith("X-DSPAM-Confidence:"):
        x = re.findall('[0-9.]+',line)
        for value in x:
            total = total + float(value)

        count += 1
    #     position = line.find(":")
    #     value = line[position + 1:]
    #     value = float(value)
    #     total = total + value
    # else:
        continue

print("Average spam confidence:", total/count)
    
