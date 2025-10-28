#set is a container
# unordered collection 
# no duplicated are allowed
# its mutable
# it does not follow insetion order
# {}
# s1={1,2,3,5,3,666,7.8}
# s1.add(1000)
# s1.add(3000)
# s1.remove(2)
# s1.discard(9)
# discard is remove number in the set if the number is not there in the set it will leave 
s1={1,2,3,5,3,666,7.8}
s2={4,9,0,10,3,5}
print(s1 | s2)
# | symbol for union
print(s1&s2)
# & for intersection
print(s1 -s2)
# - for defference