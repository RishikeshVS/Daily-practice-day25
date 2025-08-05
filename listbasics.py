# List – Ordered, Changeable, Allows Duplicates

names=["ram","sam","jack","johnny","blesvin"]
print(names)        # ['ram', 'sam', 'jack', 'johnny', 'blesvin'
print(names[0])     # ram
print(names[-3])    # jack

names[0]="raman"
print(names)        # ['raman', 'sam', 'jack', 'johnny', 'blesvin']

#append
names.append("suresh")
print(names)        # ['raman', 'sam', 'jack', 'johnny', 'blesvin', 'suresh']

#insert(index, value
names.insert(5,"ramesh")
print(names)        # ['raman', 'sam', 'jack', 'johnny', 'blesvin', 'ramesh', 'suresh']

#remove
names.remove("jack")
print(names)        # ['raman', 'sam', 'johnny', 'blesvin', 'ramesh', 'suresh']

#pop
print(names.pop())  # suresh
print(names)        # ['raman', 'sam', 'johnny', 'blesvin', 'ramesh']

#sort
names.sort()
print(names)        # ['blesvin', 'johnny', 'raman', 'ramesh', 'sam']

#reverse
names.reverse()
print(names)        # ['sam', 'ramesh', 'raman', 'johnny', 'blesvin']

#len
print(len(names))   # 5

#pop(index)
print(names.pop(2))     # raman
print(names)            # ['sam', 'ramesh', 'johnny', 'blesvin']

#extend
names2=["alice","bob"]
names.extend(names2)
print(names)        # ['sam', 'ramesh', 'johnny', 'blesvin', 'alice', 'bob']

