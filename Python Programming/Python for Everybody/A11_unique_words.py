'''Open the file romeo.txt and read it line by line. For each line, split the line into a list of words
using the split() method. The program should build a list of words. For each word on each line check
to see if the word is already in the list and if not append it to the list. When the program completes,
sort and print the resulting words in python sort() order as shown in the desired output.
You can download the sample data at http://www.py4e.com/code3/romeo.txt 

Desired Output
['Arise', 'But', 'It', 'Juliet', 'Who', 'already', 'and', 'breaks', 'east', 'envious', 'fair',
'grief', 'is', 'kill', 'light', 'moon', 'pale', 'sick', 'soft', 'sun', 'the', 'through', 'what', 
'window', 'with', 'yonder'] '''

file_name = input("Enter file name: ")
file_open = open(file_name)
list_words = []
for line in file_open:
	line = line.split()
	for words in line:
		if words not in list_words:
			list_words.append(words)
list_words.sort()
print(list_words)