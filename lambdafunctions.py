# lam1=lambda:"good morning"
# print(lam1())
# #map function

# list1=[1,2,3,4,5,6]
# print(id(list1))
# print(id(list(filter(lambda x: x % 3 == 0,list1))))
# #filter 

# from functools import reduce
# print(reduce(lambda a,b :a+b,[1,2,3,4,4,5,1]))
# #reduce

# print(reduce(lambda a,b :a*b,[1,2,3,4,5]))
# print(reduce(lambda a, b: b if b > a else a,[1,2,3,4,5]))
# print(reduce(lambda a, b: b if b < a else a,[1,2,3,4,5]))
# #reduce examples

# fibnocci series


# num1,num2=0,1
# n=10
# for i in range(n):
#     print(num1)
#     third_num=num1+num2
#     num1= num2
#     num2=third_num

# for i in range(n):
#     print(num1)
#     num1=num2
#     num2=num1 +num2

# for i in range(n):
#         print(num1)
#         num1,num2=num2,num1+num2




# n=153
# num1=len(str(n))
# print(num1)
# # sum=0
# # for i in range(n):
# #     i**3
# #     sum+=i
# #     print(i)



n=int(input("enter a number"))
temp=n
l=len(str(n))
sum=0
while temp>0:
    cll=temp%10
    sum+=cll**l
    temp=temp//10
if sum==n:
    print("armstrong")
else:
    print("not armstrong")


    
