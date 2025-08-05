# Tuple – Ordered, Unchangeable (Immutable), Allows Duplicates

person=("ram",21,"male","sam",25,"male","riya",23,"female")
print(person)           # ('ram', 21, 'male', 'sam', 25, 'male', 'riya', 23, 'female')
print(person[0])        # ram
print(person[-2])       # 23

#slice
print(person[0:2])      # ('ram', 21) (slicing)
print(person[3:6])      # ('sam', 25, 'male') (slicing with multiple indices)

#index
print(person.index("riya"))  # 6 (finds the index of the first occurrence of "riya")