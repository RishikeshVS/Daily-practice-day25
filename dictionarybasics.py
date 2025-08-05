# Key-Value Pairs, Unordered (ordered in Python 3.7+), Changeable

mydict={"id":1,"name":"samson","age":24,"gender":"male"}
print(mydict)   #{'id': 1, 'name': 'samson', 'age': 24, 'gender': 'male'}

# Accessing values
print(mydict["name"])       # samson
res=mydict["age"]=21        
print(res)                  # 21

#get
print(mydict.get("name"))   # samson
print(mydict.get("height", "Not Found"))  # Not Found (default value if key doesn't exist)

#keys
print(mydict.keys())        # dict_keys(['id', 'name', 'age', 'gender'])

#values
print(mydict.values())      # dict_values([1, 'samson', 24, 'male'])

#items
print(mydict.items())       # dict_items([('id', 1), ('name', 'samson'), ('age', 21), ('gender', 'male')])

#pop
print(mydict.pop("age"))    # 21 (removes the key-value pair with key 'age')
print(mydict)               # {'id': 1, 'name': 'samson', 'gender': 'male'}

#update
mydict.update({"height":180,"weight":75})
print(mydict)               # {'id': 1, 'name': 'samson', 'gender': 'male', 'height': 180, 'weight': 75}