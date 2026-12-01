# Function :-
# -------------
''' Function Is a reuseable block of code or set up Instructions which is used to perform a specific task , whenever we call .
--> Functions are help us to organize programs , reduce repetition and make the code easier to understand and maintain .
--> We will use the function to reuse the code again and again .

Why ?

1. Avoid writing the same code multiple times .
2. "def" keyword we should use to define a function .
3. Better for code readability . 

--> There are two types of functions we have ,
        1. Inbuild / pre-defined function
        2. userdefined function 

--> In that two function Inbuild function is anybody can access .
--> User defined function can use only the person who has build .
--> Build in function anyone can access , like len() , print() , input() , etc .
--> User-defined functions created by programmers by using "def" keyword .

Syntax:- def function_name([parameter]):      //function declaration
                statement 1
                statement 2                   // Function body / Implematation
                .....
                .....
                return data1, data2.....
        function_name([arguments])            // Function Calling 
        
        
'''

# Example without a function:
# a = 10
# b = 20
# print(a + b)
# x = 30
# y = 40
# print(x + y)

# Here, we are repeating the addition logic.

# example 1:-
# -----------

# def wish():
#     print("hello")
# wish()

# for i in range(10):
#     wish()

'''
op:-
hello
hello
hello
hello
hello
hello
hello
hello
hello
hello
hello '''


# example 2:-
# -----------
# def wish(name):
#     print("hello",name)
# name = input("enter your name:")
# wish(name)

# op:- hello rajesh

'''Q3. WAP TO ADD TWO NUMBER .'''
# # code:-
# def add(no1, no2):
#     print(no1 + no2)
# # add(10,20)
# no1 = int(input("Enter the no1:"))
# no2 = int(input("Enter the no2:"))
# add(no1 , no2)



# Return Keyword:-
# ----------------
''' It Is a keyword which is used to stop the execution of a function and return the data to the function calling .
--> In a function only one return keyword will be executed .
--> It will stops the entire function .
--> We should use return keyword inside functions only .
--> It will return a value to the function calling .
--> Function execution ends Immediately .'''

'''Q4. WAP TO RETURN "EVEN" IF THE GIVEN NUMBER IS EVEN ELSE RETURN "ODD" .'''
# code:-
# def even_odd(no):
#     if no%2 == 0:
#         return "even"
#     else:
#         return "odd"
# no = int(input("Enter the no:"))
# print(even_odd(no))

'''IMPORTANT:- If we print any value it will not return the value to the function calling so whenever we call the function it will return None . , so instead of print we will return the value , so it will pass the value to the function calling .'''

# without return 
# def wish():
#     print("hello")
# print(wish())

'''
op:- 
    hello
    None
'''

# with return
# def wish():
#     return "hello"
# print(wish())

# op:- hello


'''Q5. WAP TO CHECK THE GIVEN PASSWORD IS VALID OR NOT , IF IT IS VALID RETURN TRUE ELSE RETURN FALSE .'''
# code:-

# def password_validation(password):
#     u_count = 0
#     l_count = 0
#     s_count = 0
#     n_count = 0

#     if len(password) > 7:
#         for i in password:
#             if i.isupper():
#                 u_count+=1
#             elif i.islower():
#                 l_count+=1
#             elif i.isdigit():
#                 n_count+=1
#             else:
#                 s_count+=1
#         if u_count!=0 and l_count!=0 and u_count!=0 and s_count!=0:
#             return True
#         else:
#             return False
#     else:
#         return False
# password = input("Enter the password:")
# res = password_validation(password)
# if res:
#     print("Account is created")
# else:
#     print("Account is not created ")


# Parameters in Python:-
# -----------------------
'''Parameters are variables written inside the parentheses of a function definition. They receive values when the function is called.'''
# 1. Basic example:-
# ------------------
# def add(a, b):    
#     print(a + b)
# add(10, 20)

# Output:30

'''Let's understand step by step:
- def add(a, b): → Here, a and b are parameters.
- add(10, 20) → Here, 10 and 20 are arguments.
- a receives 10.
- b receives 20.
- print(a + b) → prints 30.

'''

# Arguments in Python:-
# ---------------------
''' Arguments are the actual values that we pass to a function when calling it.

  In simple words:
  ----------------
  Parameter: Variable that receives a value.
  Argument: Actual value passed to a function.

1. Basic example:-
------------------
def add(a, b):    
    print(a + b)
add(10, 20)

Output: 30

Here:
a, b → Parameters.
10, 20 → Arguments.

'''

# 2. Types of arguments in Python
# -------------------------------
'''Python has four commonly taught types of arguments. 
        1. Positional argument
        2. Keyword argument
        3. Default argument
        4. Variable-length arguments
'''

# 1. Positional argument:-
# -------------------------
''' Values are passed according to their position.'''
# ex1:-
# def student(name, age):    
#     print(name, age)
# student("Rajesh", 22)

# Output: Rajesh 22
# Here, "Rajesh" goes to name, and 22 goes to age.

# ex2:-
# def sample(a,b,c,d):
#     print(a,b,c,d)
# sample(1,2,3,4)

# op:- 1 2 3 4


# 2. Keyword argument:-
# ----------------------
''' Values are passed using parameter names. '''
# ex1:-
# def student(name, age):    
#     print(name, age)
# student(age=22, name="Rajesh")

# Output: Rajesh 22
# Notice that the order doesn't matter because we specify the parameter names.

'''Remember:- Important thing is after keyword argument we can't pass the positional argument , If we want positional argument we should pass the argument before the keyword argument , else It will raises an error .

example:- for Incorrect
def sample(a,b,c,d):
    print(a,b,c,d)
sample(a=10,b=20,30,40)

op:- SyntaxError: positional argument follows keyword argument

example:- for Correct
def sample(a,b,c,d):
    print(a,b,c,d)
sample(30,40,c=10,d=20)

op:- 30,40,10,20                '''

''' By using keyword argument we should pass the value by using exact parameter name Otherwise It will raises an error.

for example:-
def sample(a,b,c,d):
    print(a,b,c,d)
sample(a=10,b=20,c=30,e=50)

op:-  TypeError: sample() got an unexpected keyword argument 'e'

Because the "e" is not an argument name .

'''

'''And one more important thing is , if we pass one argument by this position then we can't use the same parameter again to pass the value , It will raises an error .

for example:-
def sample(a,b,c,d):
    print(a,b,c,d)
sample(20,a=30,c=40,d=30)

op:- TypeError: sample() got multiple values for argument 'a'

Look at here we have passed the 20 in the position of "a" , again we are try to pass the value to the "a" argument that is why it will retunr TypeError .
'''


# Combination of positional and keyword arguments:-
# --------------------------------------------------
''' Whenever we use both positional and keyword arguemnt at a time we should always starts with the positonal arguments then followed by the keyword arguments .'''

# examples:-
# ----------
# def sample(a,b,c,d,e,f):
#     print(a,b,c,d,e,f)
# sample(1,2,3,4,5,6)                      # by using only positional argument 
# sample(a=10,b=20,c=30,d=40,e=50,f=60)    # by using only keyword arguemnt 
# sample(100,200,300,d=400,e=500,f=600)    # combination of both positional and keyword argument 


'''IMP:- If we pass keyword argument , It will raises an error .

def sample(a,b,c,d,e,f):
    print(a,b,c,d,e,f)
sample(a=1,b=2,3,4,5,6)

op:- SyntaxError: positional argument follows keyword argument 

'''


# Only positional arguments:-
# ---------------------------
''' If we want only positional argument then we use a slash(/) after all the parameters . '''
# example:-
# def sample(a,b,c,d,/):
#     print(a,b,c,d)
# sample(1,2,3,4)

# op:- 1 2 3 4

'''IMP:- If we use here keyword argument it will raises an error .'''
# example:-
# def sample(a,b,c,d,/):
#     print(a,b,c,d)
# sample(1,2,c=3,d=4)

# op:- TypeError: sample() got some positional-only arguments passed as keyword arguments: 'c, d'


'''If we want only positional argument with keyword argument then we can pass keyword argument after the slash(/) .'''
# example:-
# def sample(a,b,/,c,d):
#     print(a,b,c,d)
# sample(10,20,30,d=40)

# op:- 10 20 30 40



# Only keyword argument:-
# ------------------------
''' If we want only keyword arguments before all the parameter start with "*" .'''
# example:-
# def sample(*,a,b,c,d):
#     print(a,b,c,d)
# sample(a=10,b=20,c=30,d=40)

# op:- 10 20 30 40

'''It will raises an error , If we pass positional argument here .'''
# example:-
# def sample(*,a,b,c,d):
#     print(a,b,c,d)
# sample(10,20,c=30,d=40)

# op:- TypeError: sample() takes 0 positional arguments but 2 positional arguments (and 2 keyword-only arguments) were given

'''If we want keyword argument with positional we should pass positional argument before the "*" .'''
# example:-
# def sample(a,b,*,c,d,e):
#     print(a,b,c,d,e)
# sample(1,2,c=10,d=30,e=50)

# op:- 1 2 10 30 50

# def sample(a,b,*,c,d,e):
#     print(a,b,c,d,e)
# sample(1,2,10,d=30,e=50)

# op:- TypeError: sample() takes 2 positional arguments but 3 positional arguments (and 2 keyword-only arguments) were given


# Combination of only positional and only keywords arguments:-
# -------------------------------------------------------------
# example:-
# def sample(a,b,c,/,*,d,e,f):
#     print(a,b,c,d,e,f)
# sample(1,2,3,d=4,e=5,f=6)

# op:- 1 2 3 4 5 6

'''IMP:- If we want only positional argument and only keyword argument we always start with positional argument , otherwise it will raises an error .'''
# example:-
# def sample(*,a,b,c,d,e,f,/):
#     print(a,b,c,d,e,f)
# sample(a=10,b=20,c=30,40,50,60)

# op:- SyntaxError: / must be ahead of *



# Default argument:-
# -------------------
''' A parameter has a default value. If we don't pass an argument for it, Python uses that default .'''
# example:-
# def student(name, age=22):
#     print(name, age)

# student("Rajesh")
# student("Rahul", 23)

'''op:-
        Rajesh 22
        Rahul 23        '''

'''Look at here, It didn't raise an any error , because we have default value as "22" , so If we will not pass any value it will take the default value as an argument .'''

# example2:-
# def add(a,b,c=0,d=0,e=0):
#     print(a+b+c+d+e)
# add(10,20)
# add(10,20,30)
# add(10,20,30,40)
# add(10,20,30,40,50)

'''op:-
30
60
100
150 '''

'''Q2. WAP TO FIND THE PRODUCT OF MIN AND MAX 5 NUMBERS .'''
# def product(a,b,c,d=1,e=1):
#     print(a*b*c*d*e)
# product(1,2,3)
# product(1,2,3,4,5)

'''op:-
6
120
'''


# 4. Variable-length arguments:-
# --------------------------------

''' Used when we don't know in advance how many arguments will be passed.

There are two types:
    1. *args  collects extra positional arguments into a tuple.
    2. **kwargs  collects extra keyword arguments into a dictionary.'''

# Example of *args:-
# ------------------
# def add(*args):    
#     print(args)
# add(10, 20, 30, 40)

# Output: (10, 20, 30, 40)


# Example of **kwargs:-
# ----------------------
# def student(**kwargs):    
#     print(kwargs)
# student(name="Rajesh", age=22, course="Python")

# Output: {'name': 'Rajesh', 'age': 22, 'course': 'Python'}


''' Difference between parameters and arguments
                Parameters	                                            Arguments
        Written in function definition	                        Passed during function call
            Receive values	                                           Provide values
            Example: a, b	                                           Example: 10, 20
        
'''


# Packing and Unpacking in Python
# -------------------------------

'''Packing and unpacking are commonly used with tuples, lists, and function arguments in Python.'''


# 1. Packing:- 
# ---------------------------------------------
''' Packing means collecting multiple values into a single variable or collection. 
--> There are two types of Packing .
        1. Single Packing / Tuple Packing
        2. Double Packing / Dictionary Packing '''

# 1. Single / Tuple Packing:-
# ----------------------------
''' It is a phenomenon of grouping all Indivisual values together in the form of tuple .'''
# Example:-
# a = 10, 20, 30, 40
# print(a)
# print(type(a))

# Output: (10, 20, 30, 40)
# <class 'tuple'>
# Here, multiple values are packed into a single tuple a.

# Another example:
# a = (10, 20, 30)
# All three values are packed into one tuple.

# example3:-
# def sample(*args):
#     print(args)
#     print(type(args))
# sample(1,2,3,4,5,6)

# op:- (1, 2, 3, 4, 5, 6)


# 2 . Double / Dictionary Packing:-
# ---------------------------------
''' It is a phenomenon of grouping key value pairs together in the form of dictionary .
--> Here it is mandatory to pass both key and value pairs .'''
# example:-
# def  pack(**kwargs):
#     print(type(kwargs))
#     print(kwargs)
# pack(a=10,b=20,c=30,d=40)

'''op:-
<class 'dict'>
{'a': 10, 'b': 20, 'c': 30, 'd': 40}  '''


# Combination of both Single and Double Packing
# ----------------------------------------------
''' If we pass both Single and Double Packing always we should start with Single then followed by Double Packing .'''
# example:-
# def pack(*args,**kwargs):
#     print(type(args))
#     print(type(kwargs))
#     print(args)
#     print(kwargs)
# pack(10,20,30,40,a=10,b=20,c=30,d=40)

'''op:-
<class 'tuple'>
<class 'dict'>
(10, 20, 30, 40)
{'a': 10, 'b': 20, 'c': 30, 'd': 40}
'''


# 2. Unpacking:-
# ---------------
'''Unpacking means extracting individual values from a collection and assigning them to separate variables.
or

It is a Phenomenon of dividing in the colection into indivisual values .
'''
# Example:-
# a = (10, 20, 30)
# x, y, z = a
# print(x)
# print(y)
# print(z)

'''Output:
10
20
30
'''

'''Explanation:

- x receives 10.
- y receives 20.
- z receives 30.
'''

# example:-
# def unpack(a,b,c,d):
#     print(a,b,c,d)
#     print(a,b)
# unpack(*[10,20,30,40])
# unpack(*{"a":1,"b":2,"c":3,"d":4})
# unpack(*{1,2,16,4})

'''op:-
10 20 30 40
10 20
a b c d
a b
16 1 2 4
16 1
'''

# Unpacking using **
# -------------------
'''We can use ** to unpack a dictionary into keyword arguments.'''
# def student(name, age):    
#     print(name, age)
# dic = {"name": "Rajesh", "age": 22}
# student(**dic)

# Output: Rajesh 22
'''Here, **dic passes dictionary keys as parameter names and their values as arguments.'''

#  Important difference for interviews
'''                Packing	                            Unpacking
                --------------                      -----------------
            Collects multiple values	        Separates collection values
                    *args	                               *lst
                    **kwargs	                            **dic
            Creates a tuple or dictionary 
            in function parameters	            Passes values from a collection
            
'''


# Unpacking using *
# -----------------
'''We can use * to unpack a collection.'''
# a = [10, 20, 30]
# print(*a)

# Output:10 20 30


'''Here, *a unpacks the list elements and passes them as separate arguments to print().
'''
# Another example:
# def add(a, b, c):    
#     print(a + b + c)
# lst = [10, 20, 30]
# add(*lst)

# Output:60

# Here, *lst passes the list elements as three separate positional arguments.



























