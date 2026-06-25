from array import*
arr=array('i',[10,20,30,40,50])
key=int(input("enter elements to search:"))
if key in arr:
    print("element found")
else:
    print("element not found")
