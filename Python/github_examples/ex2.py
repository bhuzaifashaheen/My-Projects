#Question 2: Write a program which can compute the factorial of a given numbers. 
# The results should be printed in a comma-separated sequence on a single line. 
# Suppose the following input is supplied to the program: 8 Then, 
# the output should be: 40320

#Hints: In case of input data being supplied to the question,
#  it should be assumed to be a console input

fact = 1 
n = int(input("enter a number:"))
for i in range (1,n+1):
    fact = fact*i

print(fact)

#solution
# python ex2.py
# enter a number:5
# 120

#Question 3: With a given integral number n,
#  write a program to generate a dictionary that contains (i, i*i) 
# such that is an integral number between 1 and n (both included).
#  and then the program should print the dictionary. 
# Suppose the following input is supplied to the 
# program: 8 Then, the output should be: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64}

#Hints: In case of input data being supplied to the question, it should be assumed to be a console input. Consider use dict()
 
d= dict()
n = int(input("enter a number:"))
for i in range (1,n+1):
    d[i]= i*i
print(d)

#solution 
# enter a number:4
# {1: 1, 2: 4, 3: 9, 4: 16}


#Question: Write a program which accepts a sequence of comma-separated numbers from 
# console and generate a list and a tuple which contains every number. 
# Suppose the following input is supplied to the program: 34,67,55,33,12,98 
# Then, the output should be: ['34', '67', '55', '33', '12', '98']
#  ('34', '67', '55', '33', '12', '98')

# Hints: In case of input data being supplied to the question, 
# it should be assumed to be a console input. tuple() method can convert list to tuple

n = input("enter a sequence:")
l = n.split(",")
t = tuple(l)
print(l)
print(t)

#solutions
# enter a sequence:34,67,55,33,12,98
# ['34', '67', '55', '33', '12', '98']
# ('34', '67', '55', '33', '12', '98')



