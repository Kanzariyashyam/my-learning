dict={"name":"shyam",
      "age":19,
      "zender":"male",
      "profetion":"technology"
      
      }

print(dict)

#keys() 

#return all the keys and optput value is given by list

print(dict.keys())

#values()

#return all the values and optput value is given by list
print(dict.values())

#items()

#return all the items and optput value is given by list

print(dict.items())


#get(key)     #  Note   yaha ham get ke bad value me key pass nahi karte (like.. .get())  tub hame return hoga none
#they return value of key
print(dict.get("age"))



#.update({"key:value"})
#they updet the value of dicttionary

dict.update({"name":"ram"})
print("update",dict)

