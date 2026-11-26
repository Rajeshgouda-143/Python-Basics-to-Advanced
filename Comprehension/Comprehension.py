# Comprehension In Python:-
# -------------------------
''' It is an eligant way of create a list , set and dictionary .
--> It Is classified  into three types .
        1. List comprehension
        2. Set comprehension
        3. Dictionary comprehension       '''

# 1. List Comprehension:-
# ------------------------
'''It Is an elegant or shortcut way to create a List .'''

'''
1. Only For Loop
-----------------
Syntax:- [expression for variable_name in range / collection]   '''

# examples:-
# ----------
# lst = [1,2,3,4,5]
# res = [i*2 for i in lst]
# print(res)

# op:- [2, 4, 6, 8, 10]


'''Q1. WAP TO CREATE A LIST FROM THE EXISTING LIST WITH THE SQUARE OF ELEMENTS .'''
# by using normal way
# lst = [1,2,3,4]
# res=[]
# for i in lst:
#     res.append(i**2)
# print(res)

# op:-[1, 4, 9, 16]

# by using list comprehension

# lst = [1,2,3,4]
# res=[i**2 for i in lst]
# print(res)

# op:- [1, 4, 9, 16]


'''Q2. WAP TO CREATE A LIST FROM A STRING BY CONVERTING ELEMENTS INTO UPPERCASE .'''
# by using normal way
# s = "hello"
# res=[]
# for i in s:
#     res.append(i.upper())
# print(res)

# op:- ['H', 'E', 'L', 'L', 'O']

# by using list comprehension

# s = "hello"
# res=[i.upper() for i in s]
# print(res)

# op:- ['H', 'E', 'L', 'L', 'O']


'''
1. By using for and if
----------------------
Syntax:- [expression for variable_name in range / collection if condition]   '''


'''Q1. WAP TO CREATE A LIST IF THE ELEMENTS ARE EVEN .'''
# by using normal way
# lst = [1,2,3,4,5,6,7,8,9,10]
# res=[]
# for i in lst:
#     if i%2==0:
#         res.append(i)
# print(res)

# op:- [2, 4, 6, 8, 10]

#  by using list comprehension

# lst = [1,2,3,4,5,6,7,8,9,10]
# res = [i for i in lst if i%2==0]
# print(res)

# op:- [2, 4, 6, 8, 10]


'''Q2. WAP TO CREATE A LIST IF THE ELEMENT IN A LIST ARE UPPER .'''
# by using normal way
# lst = ["apple","ORANGE","mango","GRAPES","TAMARIND"]
# res = []
# for i in lst:
#     if i.isupper():
#         res.append(i)
# print(res)

# op:- ['ORANGE', 'GRAPES', 'TAMARIND']

# by using list comprehension

# lst = ["apple","ORANGE","mango","GRAPES","TAMARIND"]
# res = [i for i in lst if i.isupper()]
# print(res)

# op:- ['ORANGE', 'GRAPES', 'TAMARIND']


'''
3. By using for loop , if and else
----------------------------------
Syntax:- [expression if condition else expression for variable_name in range / collection]'''

'''Q1. WAP TO CREATE A LIST IF THE ELEMENT IS EVEN SQAURE AND ADD , IF THE ELEMENT IS ODD CUBE AND ADD .'''
# code:-
# by using normal way
# lst = [1,2,3,4,5,6,7,8,9,10]
# res = []
# for i in lst:
#     if i%2==0:
#         res.append(i**2)
#     else:
#         res.append(i**3)
# print(res)

# op:- [1, 4, 27, 16, 125, 36, 343, 64, 729, 100]

# lst = [1,2,3,4,5,6,7,8,9,10]
# res = [i**2 if i%2==0 else i**3 for i in lst]
# print(res)

# op:- [1, 4, 27, 16, 125, 36, 343, 64, 729, 100]


'''Q2. WAP TO CREATE A LIST IF THE ELEMENT IS ZERO ADD AND IF THE ELEMENT IS EVEN SQUARE AND ADD IF THE ELEMENT IS ODD CUBE AND ADD .'''
# by using normal way

# lst = [0,1,2,3,4,5,6,7,8,9,10]
# res = []
# for i in lst:
#     if i==0:
#         res.append(i)
#     elif i%2==0:
#         res.append(i**2)
#     elif i%2!=0:
#         res.append(i**3)
# print(res)

# op:-[0, 1, 4, 27, 16, 125, 36, 343, 64, 729, 100]

# by using list comprehension

# lst = [0,1,2,3,4,5,6,7,8,9,10]
# res = [i if i==0 else i**2 if i%2==0 else i**3 for i in lst]
# print(res)

# op:- [0, 1, 4, 27, 16, 125, 36, 343, 64, 729, 100]

'''Note:- Here we can't use only "if" , only "else" and can't use "elif" instead of "elif" we use "else"  .'''



# Set() comprehension():-
# ------------------------
'''Only for loop

Syntax:- {exp for v_n in range / collection}'''

'''Both for and if

Syntax:- {exp for v_n in range / collection if cond }'''

'''By all for , if and else

Syntax:- {exp if cond else exp for v_n in range / collection }'''

# examples:-
# lst = [1,2,3,4,1,2,4,3,5]
# s = set()
# for i in lst:
#     s.add(i)
# print(s)

# op:- {1, 2, 3, 4, 5}

# by using set comprehension
# lst = [1,2,3,4,1,2,4,3,5]
# res = {i for i in lst}
# print(res)

# op:- {1, 2, 3, 4, 5}


'''WAP TO CREATE A SET FROM A STRING IF THE ELEMENT IS VOWEL ADD TO SET .'''
# s = "abcdefghi"
# res = set()
# for i in s:
#     if i.lower() in "aeiou":
#         res.add(i)
# print(res)

# op:- {'a', 'e', 'i'}

# by  using set comprehension

s = "abcdefghi"
res={i for i in s if i.lower() in "aeiou"}
print(res)

# op:- {'a', 'i', 'e'}



# Dictionary Comprehension:-
# ---------------------------
'''Only for loop

Syntax:- { key:value for v_n in range / collection }'''

'''Both for and if

Syntax:- { key:value for v_n in range / collection if condition }'''

'''All for , if , and else

Syntax:- { key:value if cond else value for v_n in range / collection }'''

# examples:-

'''Q1. WAP TO CREATE A DICTIONARY FROM A LIST WITH INDEX AS KEY AND ELEMENT AS VALUE .'''
# by using normal way

# lst = ["a","b","c","d"]
# dic = {}
# for i in range(len(lst)):
#     key = i
#     value = lst[i]
#     dic[key] = value
# print(dic)

# By using enumerate

# lst = ["a","b","c","d"]
# dic={}
# for i,j in enumerate(lst):
#     dic[i] = j
# print(dic)

# By using Dictionary Comprehension

# lst = ["a","b","c","d"]
# dic = {i:lst[i] for i in range(len(lst))}
# print(dic)

# op:- {0: 'a', 1: 'b', 2: 'c', 3: 'd'}


'''Q2. WAP TO CREATE A DICTIONARY FROM A LIST IF THE INDEX IS EVEN KEY IS THE INDEX AND VALUE WILL BE ELEMENT AND IF INDEX IS ODD KEY IS THE INDEX BUT VALUE WILL BE REVERSED ELEMENT .'''
# lst = ["apple","orange","mango","grapes"]
# dic = {}
# for i in range(len(lst)):
#     key = i
#     if i%2==0:
#         value = lst[i]
#     elif i%2!=0:
#         value = lst[i][::-1]
#     dic[key] = value
# print(dic)

# op:- {0: 'apple', 1: 'egnaro', 2: 'mango', 3: 'separg'}

# by using enumerate 
# lst = ["apple","orange","mango","grapes"]
# dic = {}
# for i,j in enumerate(lst):
#     if i%2==0:
#         dic[i] = j
#     elif i%2!=0:
#         dic[i] = j[::-1]
# print(dic)

# by using dictionary comprehension

# lst = ["apple","orange","mango","grapes"]
# dic = {i:lst[i] if i%2==0 else lst[i][::-1] for i in range(len(lst))}
# print(dic)

# op:- {0: 'apple', 1: 'egnaro', 2: 'mango', 3: 'separg'}


