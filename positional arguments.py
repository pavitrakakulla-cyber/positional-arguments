#keyword and positional arguments
'''def Details(id,name,mailid):
    id=10
    name="pavithra"
    mailid="pavi@gmail.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''


'''def Details(id,name,mailid):
    print(id,name,mailid)
    Details(id="id",name="name",mailid="mailid")
    Details(id=20,name="pooja",mailid="p@gmail.com")
    Details(id=30,name="anu",mailid="a@gmail.com")
    Details(40,"sree","s@gmail.com")
    Details("siva","s@gmail.com",90)
    Details(mailid="d@gmail.com",id=60,name="pavithra")'''



'''a=10
b=20
a,b=b,a
print(a,b)'''

'''a=10
b=20
print("a=",b)
print("b=",a)'''

'''a=30
b=40
temp=a
a=b
b=temp
print("a=",a)
print("b=",b)'''

'''a=10
b=20
a=a+b
b=a-b
a=a-b
print(a)
print(b)'''


'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("after swapping a=%d,b=%d" %(a,b))'''


#default arguments
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery("sugar",100)'''

'''def Grocery(item="rice",price=1500):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery()'''

'''def Grocery(item,price=200):
    print("item is %s" %item)
    print("price is %d" %price)
Grocery("dal")'''


'''def Cake(name,price,quantity):
    print("cake name is %s" %name)
    print("price is %d" %price)
    print("quantity is %i " %quantity)
Cake("venilla",300,1)'''

'''def Cake(name="butterscoth",price=500,quantity=2):
    print("cake name is %s" %name)
    print("price is %d" %price)
    print("quantity is %i " %quantity)
Cake()'''

#*arguments(*is used to unpack the arguments)
'''a=[1,2,3,4,5]
print(a)
print(*a)
print(type(a))'''

'''b=(1,2,3,4,5)
print(b)
print(*b)
print(type(b))'''

'''a={4,5,6,7,8}
print(a)
print(*a)
print(type(a))'''

'''a={"name":"pavi","year":2026,"month":3}
print(a)
print(*a)
print(type(a))'''

'''a="codegnan"
print(a)
print(*a)'''

'''a,b,c=2,3,4,5,6,7,8,9
print(a)
print(b)
print(c)#error'''

'''a,b,c=1,2,3
print(a)
print(b)
print(c)'''

'''a,b,*c=2,3,4,5,6,7,8
print(a)
print(b)
print(*c)'''

'''a,*b,c=2,3,4,5,6,7,8
print(a)
print(*b)
print(c)'''

'''*a,b,c=2,3,4,5,6,7,8
print(*a)
print(b)
print(c)'''

'''a,b,c="codegnan"
print(a)
print(b)
print(c)#error

a,b,c="cod"
print(a)
print(b)
print(c)'''

'''a,b,*c="codegnan"
print(a)
print(b)
print(*c)'''

'''a,*b,c="codegnan"
print(a)
print(*b)
print(c)'''


















































