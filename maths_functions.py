def add(a, b):
    return a+b
def substract(a, b):
    return a-b
def multiply(a, b):
    return a*b 
def divide(a, b):
  if b==0:
      return "BKL, Zero se divide nhi hota koi bhi number!"
  return a/b



print("MENU SE BTA KYA KRNA HAI")
print('menu:-')
print('1. add')
print('2. substract')
print('3. multiplky')
print('4. divide')



choice= int(input("bol:"))
if choice in [1,2,3,4]:
    a= float(input("pehla number daal:"))
    b= float(input("dusra number daal:"))
    if choice == 1:
        print("le re lund ke:", add(a, b))
    elif choice ==2:
        print("le madhrchod:", substract(a, b))
    elif choice ==3:
        print("yeh le bhosdi:", multiply(a, b))
    elif choice ==4:
        print("iski gand 2 baar marke answer aaya hai:", divide(a, b))

    