# product = ['a','b','c','d']
# price = [1200,3000,333,445]
# product = {}.fromkeys(product,0)
# print(product)

product = ['a','b','c','d']
price = [1200,3000,333,445]
product = {}.fromkeys(product,0)
pr={}
i=0
for x,y in zip (product,price):
    pr.setdefault(x,y)
print(pr)