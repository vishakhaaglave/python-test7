from book import book
books={}
while True:
    print("\n1.Add book")
    print("2.Delete book")
    print("3.Display book")
    print("4. Search book")
    print("5.Exit")

    ch= int(input("enter choices:"))

    if ch==1:
        id=int(input("enter ID:"))
        name=input("enter name:")
        price=float(input("enter price:"))
        author=input("enter author:")

        books[id]=book(id,name,price,author)
        print("book added")

    elif ch==2:
        id=int(input("enter id:"))
        if id in books:
            del books[id]
            print("books deleted")
        else:
            print("book not found")

    elif ch==3:
        for b in books.values():
            print(b.id,b.name,b.price,b.author)

    elif ch==4:
        id=int(input("enter id:"))
        if id in books:
            b=book[id]
            print(b.id,b.name,b.price,b.author)
        else:
            print("book not found")

    elif ch==5:
        break
    else:
        print("invalid choice")