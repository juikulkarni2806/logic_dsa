
class Node:
    def __init__(self, bid, name, author, price):
        self.bid = bid
        self.name = name
        self.author = author
        self.price = price
        self.next = None


class LL:
    def __init__(self):
        self.head = None

    # 1. Add book at beginning
    def add_begin(self, bid, name, author, price):
        new = Node(bid, name, author, price)

        new.next = self.head
        self.head = new

        print("Book Added Successfully!")

    # 2. Add book at end
    def add_end(self, bid, name, author, price):
        new = Node(bid, name, author, price)

        if self.head is None:
            self.head = new
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new

        print("Book Added Successfully!")

    # 3. Insert book at position
    def insert_position(self, bid, name, author, price, pos):
        new = Node(bid, name, author, price)

        if pos < 1:
            print("Invalid Position!")
            return

        if pos == 1:
            new.next = self.head
            self.head = new
            print("Book Added Successfully!")
            return

        temp = self.head
        i = 1

        while temp is not None and i < pos - 1:
            temp = temp.next
            i = i + 1

        if temp is None:
            print("Invalid Position!")
            return

        new.next = temp.next
        temp.next = new

        print("Book Added Successfully!")

    # 4. Delete book by ID
    def delete_book(self, bid):
        if self.head is None:
            print("Library is Empty!")
            return

        if self.head.bid == bid:
            self.head = self.head.next
            print("Book Deleted Successfully!")
            return

        temp = self.head

        while temp.next is not None:
            if temp.next.bid == bid:
                temp.next = temp.next.next
                print("Book Deleted Successfully!")
                return

            temp = temp.next

        print("Book Not Found!")

    # 5. Search book by ID
    def search_book(self, bid):
        if self.head is None:
            print("Library is Empty!")
            return

        temp = self.head

        while temp is not None:
            if temp.bid == bid:
                print("Book Found!")
                print("Book ID:", temp.bid)
                print("Book Name:", temp.name)
                print("Author:", temp.author)
                print("Price:", temp.price)
                return

            temp = temp.next

        print("Book Not Found!")

    # 6. Display all books
    def display(self):
        if self.head is None:
            print("Library is Empty!")
            return

        temp = self.head

        while temp is not None:
            print("\nBook ID:", temp.bid)
            print("Book Name:", temp.name)
            print("Author:", temp.author)
            print("Price:", temp.price)
            print("----------------------")

            temp = temp.next

    # 7. Count total books
    def count_books(self):
        temp = self.head
        count = 0

        while temp is not None:
            count = count + 1
            temp = temp.next

        print("Total Books:", count)

    # 8. Find highest priced book
    def highest_price(self):
        if self.head is None:
            print("Library is Empty!")
            return

        temp = self.head
        high = self.head

        while temp is not None:
            if temp.price > high.price:
                high = temp

            temp = temp.next

        print("Book with Highest Price:")
        print("Book ID:", high.bid)
        print("Book Name:", high.name)
        print("Author:", high.author)
        print("Price:", high.price)


# Main program

l = LL()

while True:
    print("\nLIBRARY BOOK MANAGEMENT")
    print("1. Add Book at Beginning")
    print("2. Add Book at End")
    print("3. Insert Book at Position")
    print("4. Delete Book")
    print("5. Search Book")
    print("6. Display All Books")
    print("7. Count Total Books")
    print("8. Highest Priced Book")
    print("9. Exit")

    ch = int(input("Enter Choice: "))

    if ch == 1:
        bid = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")
        price = float(input("Enter Price: "))

        l.add_begin(bid, name, author, price)

    elif ch == 2:
        bid = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")
        price = float(input("Enter Price: "))

        l.add_end(bid, name, author, price)

    elif ch == 3:
        bid = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")
        price = float(input("Enter Price: "))
        pos = int(input("Enter Position: "))

        l.insert_position(bid, name, author, price, pos)

    elif ch == 4:
        bid = int(input("Enter Book ID to Delete: "))
        l.delete_book(bid)

    elif ch == 5:
        bid = int(input("Enter Book ID to Search: "))
        l.search_book(bid)

    elif ch == 6:
        l.display()

    elif ch == 7:
        l.count_books()

    elif ch == 8:
        l.highest_price()

    elif ch == 9:
        print("Program Stopped!")
        break

    else:
        print("Invalid Choice!")
