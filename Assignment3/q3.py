
'''
list1=[1,2,3,4,5,6]
list2=[7,8,9,0,12,13,14]
'''

list1=list(map(int,input("Enter the number").split()))
list2=list(map(int,input("Enter the number").split()))
list3=list1+list2

list3.sort()
print(list3)