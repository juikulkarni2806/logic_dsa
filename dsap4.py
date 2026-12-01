
class Node:
    def __init__(self, pid, name, burst):
        self.pid = pid
        self.name = name
        self.burst = burst
        self.next = None


class CSLL:
    def __init__(self):
        self.head = None
        self.current = None

    # Add process
    def add_process(self, pid, name, burst):
        new = Node(pid, name, burst)

        if self.head is None:
            self.head = new
            new.next = self.head
            self.current = new
        else:
            temp = self.head

            while temp.next != self.head:
                temp = temp.next

            temp.next = new
            new.next = self.head

        print("Process Added Successfully!")

    # Display all processes
    def display(self):
        if self.head is None:
            print("No Processes Available!")
            return

        temp = self.head

        print("\nProcess ID\tName\tBurst Time")

        while True:
            print(temp.pid, "\t\t", temp.name, "\t", temp.burst)
            temp = temp.next

            if temp == self.head:
                break

    # Execute next process
    def execute_next(self):
        if self.current is None:
            print("No Processes Available!")
        else:
            print("Executing Process:")
            print("Process ID:", self.current.pid)
            print("Process Name:", self.current.name)
            print("Burst Time:", self.current.burst)

            self.current = self.current.next

    # Display current process
    def current_process(self):
        if self.current is None:
            print("No Processes Available!")
        else:
            print("Current Process ID:", self.current.pid)
            print("Current Process Name:", self.current.name)
            print("Burst Time:", self.current.burst)

    # Remove process by ID
    def remove_process(self, pid):
        if self.head is None:
            print("No Processes Available!")
            return

        temp = self.head
        prev = None

        # Search for process
        while True:
            if temp.pid == pid:
                break

            prev = temp
            temp = temp.next

            if temp == self.head:
                print("Process Not Found!")
                return

        # Only one process
        if temp.next == self.head and temp == self.head:
            self.head = None
            self.current = None

        # Delete first process
        elif temp == self.head:
            last = self.head

            while last.next != self.head:
                last = last.next

            self.head = self.head.next
            last.next = self.head

            if self.current == temp:
                self.current = self.head

        # Delete last or middle process
        else:
            prev.next = temp.next

            if self.current == temp:
                self.current = temp.next

        print("Process Removed Successfully!")

    # Count processes
    def count_processes(self):
        if self.head is None:
            print("Total Processes: 0")
            return

        count = 0
        temp = self.head

        while True:
            count = count + 1
            temp = temp.next

            if temp == self.head:
                break

        print("Total Processes:", count)


# Main program
c = CSLL()

while True:
    print("\n----- ROUND ROBIN CPU SCHEDULING -----")
    print("1. Add Process")
    print("2. Remove Process")
    print("3. Display All Processes")
    print("4. Execute Next Process")
    print("5. Display Current Process")
    print("6. Count Processes")
    print("7. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        pid = int(input("Enter Process ID: "))
        name = input("Enter Process Name: ")
        burst = int(input("Enter Burst Time: "))
        c.add_process(pid, name, burst)

    elif ch == 2:
        pid = int(input("Enter Process ID to Remove: "))
        c.remove_process(pid)

    elif ch == 3:
        c.display()

    elif ch == 4:
        c.execute_next()

    elif ch == 5:
        c.current_process()

    elif ch == 6:
        c.count_processes()

    elif ch == 7:
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice!")
