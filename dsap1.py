class Node:
    def __init__(self,sid,name,marks):
        self.sid=sid
        self.name=name
        self.marks=marks
        self.next=None
class LL:
    def __init__(self):
        self.head=None

    def add_student(self,sid,name,marks):
        new=Node(sid,name,marks)
       
        if self.head is None:
            self.head=new
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new

    def search_student(self,sid):
        if self.head is None:
            print("No Student Present!")
            return
        temp=self.head
        while temp is not None:
            if temp.sid==sid:
                print("Student Found!")
                return
            temp=temp.next

        print("Student not Found!")
    def display_student(self):
        if self.head is None:
            return "No student Present!"
        temp=self.head
        while temp is not None:
            print("Student ID:",temp.sid)
            print("Student Name:",temp.name)
            print("Student Marks:",temp.marks)
            temp=temp.next
        
l=LL()
while True:

    print("Student Management System:")
    print("Enter 1 to Add Student.")
    print("Enter 2 to search Student.")
    print("Enter 3 to display Students.")
    print("Enter 4 to stop")
    choice=int(input("Enter Choice:"))

    if choice==1:
        sid=int(input("Enter Student ID:"))
        name=input("Enter Your Name:")
        marks=int(input("Enter Marks:"))
        l.add_student(sid,name,marks)
        print("Student Added Successfully!")
        
    elif choice==2:
        sid=int(input("Enter ID to Search"))
        l.search_student(sid)
        
    elif choice==3:
        l.display_student()
        
    elif choice==4:
        break
    else:
        print("Please Enter Valid choice!")
        