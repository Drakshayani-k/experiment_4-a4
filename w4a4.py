#24331A05D4
#Reverse of a number
num=int(input("Enter a number:"))
org=num
rev=0
while(num>0):
    dig=num%10
    rev=rev*10+dig
    num//=10
print("The reverse of ",org,"is",rev)