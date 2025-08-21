# def postive_numbere (num):
#     if num >0:
#         print('positive')
#     elif num == 0:
#         print('zero')
#     else:
#         print('negative')
#         postive_negtive(num)
# def num_satus(num):
#     if num > 0:
#         return"postive"
    

     # even or odd


# def even_or_odd(num):
#     if num % 2 ==0:
#         print("even")
#     else:
#         print("odd")


# def check_status(age):
#  if age >= 18:
#     print( 'I can vote')
#   elif
#     print('i cannot vote') 


# def greatest (num1,num2):
    # return num1 if num1 >num2 else num2.......> termoniry oparater
#  if num1 > num2:
#     return num1
#  elif num1 == num2:
#    return"both are equal"
#  else:
#    return num2
# print(greatest(-9,10))..... trmoinarty operater...2


# return num1 if num >num2 else "bth are eqal"
# if num1 == num2 

def simple_calculator(n1, n2,op):
    if op=="+" or op == "add":
        print(n1+n2)
        if op =="-" or op == "sub":
            print(n1-n2)
        elif op =="*" or op ==("mul"):
            print(n1 * n2)
        elif op =="/" or op ==("div"):
         print (n1/n2)if n2 !=0  else print('not possible')

    num1=float(input("enter number"))
    num2=float(input("enter number"))
    input_op=input('enter')
    print(input_op).lower()

    simple_calculator (num1,num2,input_op)
