# Global and Local Variable
# ---------------------------
''' In Python, variables are mainly classified into two types based on where they are created and where they can be accessed:
        1. Local Variable
        2. Global Variable 
'''
# 1. Local Variable:-
# --------------------
''' A local variable is a variable declared inside a function. Its scope is limited to that function, which means it can be accessed only within the function where it is created.
--> We can only access them inside the nested method .
--> We can't modify them inside the nested method .
--> If we want to modify , we can modify them by using nonlocal keyword .

--> It can normally be accessed only inside that function.'''

# Example:-
# ----------
# def demo():    
#     a = 10    
#     print(a)
# demo()

# Output: 10


'''Explanation:
a = 10 is created inside the demo() function.
So, a is a local variable.
We can access it inside demo() only  , that is the work of a local variable . 

What happens if we access it outside?
def demo():    
    a = 10
demo()
print(a)

Output: NameError: name 'a' is not defined     

Why? Because a is a local variable, and it is not accessible outside the function.   '''





# 2. Global Variable:-
# --------------------
''' A global variable is a variable declared outside all functions. It can be accessed both inside and outside functions, throughout the module.
--> It can be accessed inside and outside functions.

--> global  always refers to the module-level variable , even when used inside a nested function. It does not modify the local variable of the enclosing function.
'''


# Example:-
# ----------
# a = 100
# def demo():    
#     print(a)
# demo()
# print(a)

'''
Output:
100
100

'''

'''Explanation:
a = 100 is created outside the function.
Therefore, it is a global variable.
We can access it inside and outside the function.  '''


# 3. Difference between Global and Local Variables
# -------------------------------------------------
'''              Local Variable	                                    Global Variable
            ---------------------                                 --------------------------
            Created inside a function	                            Created outside functions
        Normally accessed within its function	                Accessible throughout the module
        Exists during the function's execution	                Exists while its module is active
    Cannot normally be accessed outside its scope	        Can be accessed inside and outside functions'''


# 4. global Keyword
# -----------------
''' Whenever we want to convert the variable into global we use the keyword called global .

 What happens if we try to modify a global variable inside a function?'''

# Consider this example:
# a = 10
# def demo():    
#     a = 20    
#     print(a)
# demo()
# print(a)

'''
Output:
20
10
'''


'''Why?

Python treats a = 20 as a new local variable because we assigned a value to a inside the function.

The original global variable remains unchanged.
How can we modify the global variable?
We use the global keyword.
'''
# a = 10
# def demo():    
#     global a    
#     a = 20    
#     print(a)
# demo()
# print(a)

'''
Output:
20
20
'''

'''Explanation:
1. a = 10 creates a global variable.
2. global a tells Python to use the global variable.
3. a = 20 modifies the global variable.
4. Now its value is 20 everywhere.
'''

# What will be the output of this program?
# a = 100
# def demo():    
#     a = 200    
#     print("Inside:", a)
# def test():    
#     print("Inside test:", a)
# demo()
# test()
# print("Outside:", a)
'''
op:-
Inside: 200
Inside test: 100
Outside: 100
'''

# Nonlocal Keyword 
# ----------------
''' The nonlocal keyword in Python is used in nested functions to modify variables declared in the enclosing function. It allows the inner function to access and update the outer function's variable without creating a new local variable.

--> In simple words, nonlocal is used to access and modify a variable from the outer function inside an inner function.'''


# 1. Example without nonlocal
# -----------------------------
def outer():    
    a = 10    
    def inner():        
        a = 20        
        print("Inner:", a)    
    inner()    
    print("Outer:", a)
outer()



'''
Output:
Inner: 20
Outer: 10
'''


'''Explanation:
a = 10 is a variable in the outer function.
a = 20 creates a new local variable inside the inner function.
Therefore, the outer variable remains 10.
'''
# 2. Example with nonlocal
# ------------------------
def outer():    
    a = 10    
    def inner():        
        nonlocal a        
        a = 20        
        print("Inner:", a)    
    inner()    
    print("Outer:", a)
outer()

'''
Output:
    Inner: 20
    Outer: 20
'''

'''Explanation:
1. a = 10 is created inside the outer function.
2. inner() is a nested function.
3. nonlocal a tells Python to use the a variable from the nearest enclosing function.
4. a = 20 modifies that outer variable.
5. Therefore, both print statements display 20.
'''


# 3. Difference between Global, Local and Nonlocal
# -------------------------------------------------
'''            Keyword Type	                                Meaning
        -------------------------                --------------------------------------
            Local Variable                          created inside a function.
            Global Variable                         created outside all functions.
            Nonlocal                            Refers to a variable in the nearest enclosing function.      '''

'''Understand the scope visually
Global scope
a = 100
Outer function
b = 20
Inner function
nonlocal b → modifies outer b

c = 30 → creates local c'''




'''4. Important interview points
- global modifies a variable at module level.
- nonlocal modifies a variable in an enclosing function.
- nonlocal is used only in nested functions.
- nonlocal cannot refer to a global variable directly.
- If the enclosing function does not have the referenced variable, Python raises a SyntaxError.'''


# Some examples:-

# ex1:-
# a = 10
# print(a)
# def sample():
#     a = 230
#     print(a)
#     def demo():
#         global a
#         a = 1000
#         print(a)
#     demo()
#     print(a)
# sample()
# print(a)

'''op:-
10
230
1000
230
1000
'''

'''Step-by-step explanation
Step 1: Global variable
a = 10
print(a)

Output: 10
Here, the global variable a contains 10.

Step 2: Enter the sample() function
def sample():    
    a = 230    
    print(a)

A new local variable a is created inside sample().
Output: 230

Now we have two different variables:
Global a = 10
Local a = 230

Step 3: Enter the demo() function
def demo():    
    global a    
    a = 1000   
print(a)

This is the most important part!
When Python encounters global a, it understands that we are referring to the global variable, not the local variable of sample().

Therefore:
Global a changes from 10 to 1000.
Local a inside sample() remains 230.
Output: 1000

Step 4: After calling demo()
demo()
print(a)
Now Python returns to the sample() function.

Which a will it access?

It accesses the local variable of sample() because that variable belongs to the current function.

Therefore, output is 230.

Step 5: After calling sample()
sample()
print(a)

Now we are outside the function.

Python accesses the global variable, which was changed to 1000 by demo().

Output: 1000 '''


# ex2:-
# a = 10
# print(a)
# def sample():
#     print(a)
#     def demo():
#         global a 
#         a = 1000
#         print(a)
#     demo()
#     print(a)
# sample()
# print(a)

'''op:-
10
10
1000
1000
1000
'''

# ex3:-
# def sample():
#     b = 20
#     print(b)        # 20
# sample()
# print(b)     # op:- NameError: name 'b' is not defined

# ex4:-
# def sample():
#     b = 20
#     print(b)
#     def demo():
#         print(b)
#     demo()
#     print(b)
# sample()

'''
op:-
20
20
20
'''

# ex5:-
# def sample():
#     b = 20
#     print(b)
#     def demo():
#         nonlocal b
#         b = 2000
#         print(b)
#     demo()
#     print(b)
# sample()

'''op:-
20
2000
2000
'''

# ex6:- Combination of local and global variable
# a = 10
# print(a)
# def sample():
#     global a
#     a = 100
#     b = 20
#     print(a)
#     print(b)
#     def demo():
#         global a
#         nonlocal b
#         a = 1000
#         b = 200
#         c = 30
#         print(a)
#         print(b)
#         print(c)
#     demo()
#     print(a)
#     print(b)
# sample()
# print(a)

'''op:-
10
100
20
1000
200
30
1000
200
1000
'''
