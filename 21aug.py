list1=[0,9,8,7]
list1.append(6)
print(list1)
list1.append(5)
print(list1)
list1.append([4,3,2,1])
print(list1)

list1=[0,9,8,7]
list1.append(6,8)#append function will take only one argument here,we have given 2 
print(list1)
list1.append(5)#here we have given 1 argument 
print(list1)
list1.append([4,3,2,1])
print(list1)


list2=[10,20,30,40]
list2.extend([50])
print(list2)
list2.extend([60])
print(list2)
list2.extend([70,80,90,100])
print(list2)


list2=[10,20,30,40]
list2.extend(50) #syntax error
print(list2)
list2.extend([60])
print(list2)
list2.extend([70,80,90,100])
print(list2)

list3=[5,10,15,20,25,30]
list3.insert(4,-5)
print(list3)

list4=[2,4,6,8,9.2,10,12,9.2]
list4.remove(9.2)
print(list4)
  
list5=[3,6,9,12,15]
list5.clear()
print(list5)

list6=[1,2,3,4,5]
list6.pop(2)
print(list6)
