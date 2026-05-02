'''set={1,3,4,5,6,6,45,6}
print(set)

#add(val)

# add the value to the set
set.add(7)

print(set)

#value ko remove karta he
print(set.remove(6))
print(set)


#set ko pura khali kar deta he or empty set return karta he
set.clear()
print(set)

# rendom value ko set se remove karta he 

print(set.pop())
print(set)

'''


set1={1,2,3,4,5,6}
set2={5,6,7,8,9}

#dono set me common value hoti he usko ak hi bar print kar ta he  
print(set1.union(set2))

#dono me jo comon hoti he use hi print karta he 

print(set1.intersection(set2))