
# for x in 'bengalore':
#     if x in ['a','e','i','o','u']:
#         print(x)
# no = [4,3,5,3,4,8,9]
# ele = []
# for a in no:
#     if a not in ele:
#         ele.append(a)
#         print(a)


# no = [4,3,5,3,4,8,9]
# ele = []
# print(ele.count(4))
# for x in no:
#     if no.count(x)==1:
#         ele.append(x)
# print(ele)

no = [4,3,5,3,4,8,9]
ele = []
p=[x for x in no if no.count(x)==1]
print(p)
