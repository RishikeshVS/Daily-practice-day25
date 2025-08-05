# Set – Unordered, No Duplicates, Changeable

colors={"red", "green", "blue", "yellow", "orange"}
print(colors)        # {'red', 'green', 'blue', 'yellow', 'orange'} (no duplicates, order not guaranteed)

#add
colors.add("purple")
print(colors)        # {'red', 'green', 'blue', 'yellow', 'orange', 'purple'}

#remove
colors.remove("blue")
print(colors)        # {'red', 'green', 'yellow', 'orange', 'purple'}

#discard (does not raise an error if the item is not found)
colors.discard("pink")
print(colors)        # {'red', 'green', 'yellow', 'orange', 'purple'}

#union
colors2={"cyan","blue","magenta"}
all_colors=colors.union(colors2)
print(all_colors)    # {'red', 'green', 'blue', 'yellow', 'orange', 'purple', 'cyan', 'magenta'}

#intersection
common1=colors.intersection({"red","cyan","yellow"})
print(common1)      # {'red', 'yellow'}

common2=colors.intersection(colors2)
print(common2)      # if nothing is common, it returns an empty set: set()

print(colors)
print(colors2)

#difference
diff1=colors.difference({"red", "cyan", "yellow"})
print(diff1)        # {'green', 'orange', 'purple'}

diff2=colors.difference(colors2)
print(diff2)        # {'red', 'green', 'yellow', 'orange', 'purple'} (no change since colors2 has no common elements)