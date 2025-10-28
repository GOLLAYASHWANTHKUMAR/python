# print(any([False,True,False]))
# print(any([4,5,0]))


# num=[3,1,5,8]
# p=any(n%2==0 for n in num)
# print(p)

# std=[40,50,60,30]
# print(all(m>=35 for m in std))

# d={a:a**2 for a in range (1,5)}
# print(d)


# st = ["hello","bengalore"]

# s=[(3,'a'),(5,'b'),(10,'x')]
# for x,y in s:
#     print(x,y)

# s=["steve", 22,40,80,90,100]
# name,age,*marks=s
# print(name, age, marks)
# print(marks)


# for i in range(1,10):
#     if(i==5):
#         break
#     print(i)


# no=[10,20,60,70,80,90,100,200]
# for x in no:
#     if x==70:
#         print(x)
#         break

# n=[40,-9,-7,80,90,-10]
# for p in n:
#     if p<0:
#         continue
#     print(p)

# i=0
# while(i<=10):
#     print(i)
#     i=i+1

# password = "admin"
# attempts = 0
# max_attempts = 3
# while(attempts<max_attempts):
#     passw=input("enter password:")
#     if passw==password:
#         print("successful")
#         break
# else:
#     attempts+=1
#     print("password required" ,attempts)
# if attempts==max_attempts:
#     print("exit","max_attempts are done")

ct = 0
num = int(input("enter a  num:"))
while(num!=0):
    ct+=1
    num=num//10
print(ct)