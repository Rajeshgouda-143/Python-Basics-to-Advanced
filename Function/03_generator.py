# Generator
# ----------
''' Generator Is used to pause the execution of a function and execute whenever we call .
--> Generator is also known as lazy Iterator .
--> Generator Is created with the help of yield keyword .
--> It is Memeory efficient .
--> We can use morethan one yield Inside a function .

Syntax:- def function_name(parameters):
                statement
                yield data

--> We can excess generators in three ways .
        1. Next()
        2. For loop
        3. Type casting
'''

# examples:-

# without yield 
'''print 1 to 5 numbers .'''
def sample():
    i = 1
    while i < 5:
        return i
    i+=1
print(sample())

# op:- 1

'''Output will come 1 because return only execute one time and give a single value as a output .'''

# with yield
# def sample():
#     i = 1
#     while i < 5:
#         yield i
#         i+=1
# res = sample()
# print(res)                  #op:- <generator object sample at 0x00000278AEC05480>

#  by using next()
# print(next(res))            #op:- 1
# print(next(res))            #op:- 2
# print(next(res))            #op:- 3
# print(next(res))            #op:- 4

'''If the iteration is out of range it will raises an error '''
# print(next(res))            #op:- StopIteration


# by using typecasting
# for i in res:
#     print(i)
'''op:-
1
2
3
4
'''

'''IMP Note:-   Whenever we want a particular value then we use next() .
            --> For loop give the value at a time , it doesn't through any error .
            --> While using Next() if the loop is false or out od range it will through an error .'''


'''Q1. WAP TO PRINT SQUARE AND QUBE OF A NUMBER AT A TIME .'''
# code:-
# def sample(no):
#     yield no ** 2
#     yield no ** 3
# no=int(input("enter the no: "))
# res = sample(no)
# print(next(res))
# print(next(res))

'''op:-
25
125
'''

'''Q2. WAP TO PRINT THE ELEMENTS WHICH ARE STARTSWTH UPPERCASE .'''
# code:-
# lst = ["Apple","mango","Qspider","facebook","Whatsapp"]
# def caps(ele):
#     for i in ele:
#         if i.istitle():
#             yield i
# res = caps(lst)
# for i in res:
#     print(i)

'''op:-
Apple
Qspider
Whatsapp
'''

'''Q3. WAP TO RETURN ALL THE ELEMENTS WHICH ARE EVEN AND DIVISIBLE BY 5 FROM 1 TO 100 .'''
# code:-
# def sample():
#     for i in range(1,100):
#         if i%2==0 and i%5==0:
#             yield i
# res = sample()
# for i in res:
#     print(i , end=" ")

'''op:- 10 20 30 40 50 60 70 80 90 '''

# or

# def sample():
#     for i in range(1,100):
#         if i%2==0 and i%5==0:
#             yield i
# print(list(sample()))

'''op:- [10, 20, 30, 40, 50, 60, 70, 80, 90] '''


# Difference between return and yield
# ----------------------------------------
'''                    return	                                             yield
            ----------------------------                        --------------------------------
        Returns a value and terminates the function.	    Produces a value and pauses the function.
        Normally used in regular functions.	                Used in generator functions.
        Does not resume the function after returning.	    Resumes execution from the paused position.
        A function call returns its result.	                A generator function call returns a generator object.      '''


'''
Advantages of Generators
-------------------------
1. Memory efficient: They produce values one at a time instead of creating the entire result in memory.
2. Lazy execution: Values are generated only when requested.
3. Useful for large data: Helpful when processing large files or datasets.
4. Preserve execution state: They remember where execution was paused.

'''



# Generator Comprehension in Python
# ----------------------------------
''' Generator comprehension (also called a generator expression) is a short and simple way to create a generator without writing a separate generator function.

--> A generator expression is an expression used to create a generator object that produces values one at a time using lazy execution, instead of storing all values in memory at once.
 
Syntax:- (expression for variable in iterable)  '''



# Example:-
a = (i for i in range(1, 6))
print(a)

# Output:
# <generator object <genexpr> at ...>


'''Here:
() → Parentheses represent a generator expression.
i → Variable.
range(1, 6) → Iterable.
a → Stores the generator object.
Important: It does not generate all values immediately. It generates values when requested.'''


# 2. How to access generator values?
# ----------------------------------
# We can use the next() function.
# a = (i for i in range(1, 6))
# print(next(a))
# print(next(a))
# print(next(a))

'''
Output:
1
2
3

Each next() call produces the next value.  '''


# 3. Generator comprehension with a condition
# --------------------------------------------
# Suppose we want to generate only even numbers.
a = (i for i in range(1, 11) if i % 2 == 0)
for i in a:    
    print(i)

'''Output:
2
4
6
8
10

Here, the condition checks whether each number is even before yielding it.'''



# 4. Generator expression vs List comprehension
# ---------------------------------------------
# This is very important for interviews.

# List comprehension:
# a = [i for i in range(1, 6)]
# print(a)

# Output: [1, 2, 3, 4, 5]


# Generator expression:
# a = (i for i in range(1, 6))
# print(a)

# Output: <generator object <genexpr> at ...>


'''               List comprehension	                                    Generator expression
                ----------------------                                      -----------------------
                Uses []	                                                    Uses ()
                Creates a list	                                            Creates a generator object
                Stores all results in the list	                            Produces values one at a time
                Eager execution	                                            Lazy execution
                Can access elements by index	                            Cannot directly access elements by index'''

# 5. Practical example: Squaring numbers
# List comprehension:
# a = [i**2 for i in range(1, 6)]
# print(a)

# Output:[1, 4, 9, 16, 25]

# Generator expression:
a = (i**2 for i in range(1, 6))
for i in a:    
    print(i)



'''Output:
1
4
9
16
25
'''
''' Both produce the same sequence of values, but they handle the values differently.
6. Important interview points
1. Generator comprehension is also called a generator expression.
2. It uses parentheses ().
3. It returns a generator object.
4. It follows lazy execution.
5. It is memory-efficient when processing large sequences.
6. Once exhausted, a generator cannot be reused without creating a new one.  '''



# Generator vs Iterator
# --------------------
# This is a common interview question.

'''
Iterator: An iterator is an object that allows us to access elements one at a time using next().

Generator: A generator is a convenient way to create an iterator using a generator function (yield) or generator expression.
'''
# Example:
def demo():    
    yield 10    
    yield 20    
    yield 30
a = demo()
print(iter(a) is a)

# Output: True


# A generator is itself an iterator.
# 3. yield from
# yield from is used to yield values from another iterable or generator.
def demo():    
    yield from [10, 20, 30]
for i in demo():    
    print(i)

'''Output:
10
20
30

Instead of writing multiple yield statements, we can delegate to another iterable. '''



# 4. send() method
# -----------------
'''The send() method sends a value into a paused generator.'''
# def demo():    
#     x = yield 10    
#     yield x
# a = demo()
# print(next(a))
# print(a.send(50))

'''Output:
10
50
'''


'''Explanation:
1. next(a) starts the generator and pauses at yield 10.
2. a.send(50) sends 50 into the paused yield expression.
3. Therefore, x receives 50.
4. The generator yields 50.
'''

# 5. close() method
# ------------------
'''The close() method stops a generator.'''
def demo():    
    yield 10    
    yield 20    
    yield 30
a = demo()
print(next(a))
a.close()
print(next(a))



'''Output:
10
StopIteration

After closing the generator, it cannot produce further values. '''



# 6. throw() method
# -----------------
'''The throw() method raises an exception at the point where the generator is paused. '''
def demo():    
    try:        
        yield 10    
    except ValueError:        
        yield "Error handled"
a = demo()
print(next(a))
print(a.throw(ValueError))



'''Output:
10
Error handled '''



'''
7. Important interview questions
Make sure you can answer these:
1. What is a generator in Python?
2. What is the difference between yield and return?
3. What is lazy execution?
4. What is the difference between a generator and an iterator?
5. What is generator comprehension?
6. What happens when we call next() after a generator is exhausted?
7. What is yield from?
8. What are send(), close() and throw()?
9. Can we reuse an exhausted generator?
10. What are the advantages of generators?
'''