'''
the defined function is a dynamic function which compares the two test; test1 and test2
it checks whether the marks are equal or different and then return the one of the two based on the comparison.
After defining the function, the program asks the user to input their marks for test1 and test2 and
the marks will be returned as an integer not a string

'''

# The dynamic function has been defined with a parameter of test and aurgements of test1 and test2 which will be used to put different values
def tests(test1, test2):
	# Here the system has put a condition to confirm whether test1 is equal to test2. This helps to make the value shareable in another function
	if test1 == test2:
		# if the condition is true, you return test1. This means to return test1 to the function so as to make it shareable in another function 
		return test1
	else:
		#If test1 is not true, you return test2. This means to return test2 to the function 
		return test2
# This prompt is used to input values of test1 and test2 they are changed from string to integer using "int"
test1 = int(input('Please enter Marks for test one: '))
test2 = int(input('Please enter Marks for test two: '))

'''
The defined function courseWrk is a dynamic function that holds parameter testsMark,
This function will used to calculate avgtestsCswork and fnltestsCswork

'''
def courseWrk(cswork):
	#We are assigning variable testsMark with a value of the function tests. 
	testsMark = tests(test1,test2)
	# We are getting the average of the cseWrk and the testsMark and we added both then divided by 2
	avgtestsCswork = (cswork + testsMark)/2
	#We are calculating fnltestsCswork which is 40% of avgtetsCswork
	fnltestsCswork = avgtestsCswork * (40/100)
	#We are printing a separating line 
	print('..............................')
	#We are printing out the final coursework marks 
	print('your final coursework marks is: ', fnltestsCswork)
	print('..............................')
#We are prompting the user to input their course work Marks
cswork = int(input('Please enter your course work Marks: '))
#We are calling upon/ inkoving the function coursework to come and print out the input values
courseWrk(cswork)
