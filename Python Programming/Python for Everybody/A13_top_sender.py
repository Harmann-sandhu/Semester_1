'''9.4 Write a program to read through the mbox-short.txt and figure out who has sent the greatest
number of mail messages. The program looks for 'From ' lines and takes the second word of those
lines as the person who sent the mail. The program creates a Python dictionary that maps the
sender's mail address to a count of the number of times they appear in the file. After the
dictionary is produced, the program reads through the dictionary using a maximum loop to
find the most prolific committer.

Desired Output
cwen@iupui.edu 5'''

dictt = dict()
file_name = input("Enter file name: ")
file_handler = open(file_name)

for lines in file_handler:
	if lines.startswith('From '):
		words = lines.split()
		dictt[words[1]] = dictt.get(words[1], 0) + 1
		
# for words in list_1:
# 	dictt[words] = dictt.get(words, 0) + 1

largest_email = None
largest_num = None

for x,y in dictt.items():
	if largest_num is None or largest_num < y:
		largest_num = y
		largest_email = x

print(largest_email, largest_num)