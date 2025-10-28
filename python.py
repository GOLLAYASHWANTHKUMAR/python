# st="hello from python"
# print(st.upper())
# print(len(st))
# print(st)
# st2=st.replace("f","F")
# print(st2)
# print(st)



# st1="yash"
# st3="kumar"
# print(st1+st3)



# p="   yash"
# print(p.lstrip())
# print(p)


# p="yashh kumar yadav"
# print(p.split(" "))


# k="yash"
# print(k.ljust(10,"*"))
# print(k.rjust(10,"@"))

# p="yash\nkumar\nyadav\nyadav"
# print(p.splitlines())
# print(p.splitlines(keepends=True))

# p="yash kumar"
# print(".".join(p))

# name="yash"
# salary=78888
# role=" developer"
# msg="hi my name is{} my salary is {} my role is  {} ".format(name,salary , role)
# print(msg)
# r="hi my name is{name} my salary is {salary} my role is  {role} ".format(salary=salary,name=name,role=role)
# print(r)

string=['apple','mango', 'banana' , 'grapes' , 'orange']
string.sort()
print(string)
st=sorted(string)
print(st)
string.sort(key=len)
string.sort(key=len,reverse=True)
print(string)

