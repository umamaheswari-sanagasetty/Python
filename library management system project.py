class library:
        def __init__(s):
            s.__dict={}
        def add_the_book(s,id_no,name):
            if id_no in s.__dict:
                print("Book ID is already exist")
            else:
                  s.__dict[id_no]=[name,True]
        def display(s):
            if s.__dict=={}:
                print("No of books are available")
            else:
                print(f"\n{'Book ID':<16}{'Book Name':<24}{'Book Status'}")
                for id_no,name in s.__dict.items():
                    if name[1]==True:
                        status="Available"
                    else:
                        status="Issued"
                    print(f"{id_no:<16}{name[0]:<24}{status}")
        def issue(s,id_no):
            if id_no in s.__dict:
                if s.__dict[id_no][1]==True:
                    s.__dict[id_no][1]=False
                    print("Book issued successfully")
                else:
                    print("Book is already issued")
            else:
                print("Book is not found")
        def returns(s,id_no):
            if id_no in s.__dict:
                if s.__dict[id_no][1]==False:
                    s.__dict[id_no][1]=True
                    print("Book returned successfully")
                else:
                    print("Book is already available")
            else:
                print("Book is not found")
        def delete(s, id_no):
            if id_no in s.__dict:
                if s.__dict[id_no][1] == True:
                    del s.__dict[id_no]
                    print("Book deleted successfully")
                else:
                    print("Return the book before deleting it")
            else:
                print("Book is not found")
a=library()
while True:
    n=int(input("Enter the option:\n1.Add the Book.\n2.List of Books.\n3.Issue the Book\n4.Return the Book.\n5.Delete the Book.\n6.EXIT\nEnter your choice:"))
    if n==0 or n>6:
        print("Please enter the correct option")
        continue
    elif n==1:
        id_no=int(input("enter the id number:"))
        name=input("enter the name of the book:")
        a.add_the_book(id_no,name)
    elif n==2:
        print("list of books in the library:")
        a.display()
    elif n==3:
        id_no=int(input("enter the id number:"))
        a.issue(id_no)
    elif n==4:
        id_no=int(input("enter the id number:"))
        a.returns(id_no)
    elif n==5:
        id_no=int(input("enter the id number:"))
        a.delete(id_no)
    elif n==6:
        break
