cart=[]
while True:
    print(".........shopping cart.........")
    print("1.Add items")
    print("2.view cart")
    print("3.Rename items")
    print("4.sort cart")
    print("5.Exit")
    choice=input("enter your choice:-")
    if choice == "1":
        item=input ("enter your item name:-")
        cart.append(item)
        print(cart,"added to the cart")
    elif choice == "2":
        if len(cart)==0:
            print("your cart is empty")
        else:
            print("items in your cart")
            for i in range(len(cart)):
                print(i+1,".",cart[i])
            print("first three items",cart[0:3])
    elif choice=="3":
        item=input("enter the input")
        if item in cart:
                cart.remove(item)
                print(item,"removed from the cart")
        else:
             print("item not fount")
    elif choice=="4":
         cart.sort()
         print("sorted cart:",cart)
    elif choice=="5":
        bill="____shopping bill___\n"+str(cart)+"\n thank you for shopping"
        print(bill)
        break
    else:
         print("invalid choice tr y again")

              
        
            

        
    
