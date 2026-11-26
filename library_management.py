import mysql.connector

class Library():
    def __init__(self):
        try:
            self.connection=mysql.connector.connect(
                user="root",
                password="password",
                host="localhost",
                database="library_management"
            )
        except:
            print("Failed To Connect")

    def create(self,title,author,category,total_copies,available_copes):
        try:
            cursor=self.connection.cursor()
            query = "insert into books(title,author,category,total_copies,available_copies)values(%s,%s,%s,%s,%s)"
            data = (title, author, category, total_copies, available_copes)
            cursor.execute(query,data)
            self.connection.commit()
            print("Book Added Successfully")
        except:
            print("Failed To Add")

    def read(self):
        try:
            cursor=self.connection.cursor()
            query="select * from books"
            cursor.execute(query)
            records=cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("Book Not Found")
        except:
            print("Failed To Read")

    def search(self,title):
        try:
            cursor=self.connection.cursor()
            query="select * from books WHERE id=%s"
            data=(title,)
            cursor.execute(query,data)
            record=cursor.fetchone()
            if record:
                print(record)
            else:
                print("Book Not Found")
        except:
            print("Invalid Book")

    def update(self,available_copies):
        try:
            cursor = self.connection.cursor()
            query = "update book set available_copies=%s where id=%s"
            data = (available_copies)
            cursor.execute(query, data)
            self.connection.commit()
            if cursor.rowcount > 0:
                print("Updated successfully")
            else:
                print("No record found")
        except:
            print("Failed to update")

l=Library()

print("MENU")

print("1. ADD BOOK")
print("2. VIEW AVAILABLE BOOK")
print("3. SEARCH BOOK")
print("4. UPDATE AVAILABLE COPIES")
print("5. DELETE BOOK")
print("6. LIBRARY SUMMARY")
print("7. EXIT")

choice=int(input("Enter Your Choice :"))

if choice==1:
    t=input("Enter The Title :")
    a=input("Enter The Author's Name :")
    tc=int(input("Enter The Total Copies :"))
    ac=int(input("Enter The Available Copies :"))
    print(t,a,tc,ac)
elif choice==2:
    l.read()
elif choice==3:
    t=input("Enter The Title :")
    print(t)
elif choice==4:
    ac=input("Enter The Available Copies :")
    print(ac)
elif choice==5:
    pass
elif choice==6:
    pass
elif choice==7:
    pass
else:
    print("INVALID CHOICE")
