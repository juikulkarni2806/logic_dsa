
class Node:
    def __init__(self, sid, name, artist, duration):
        self.sid = sid
        self.name = name
        self.artist = artist
        self.duration = duration
        self.prev = None
        self.next = None


class DLL:
    def __init__(self):
        self.head = None
        self.current = None

    # 1. Add song at beginning
    def add_begin(self, sid, name, artist, duration):
        new = Node(sid, name, artist, duration)

        if self.head is None:
            self.head = new
            self.current = new
        else:
            new.next = self.head
            self.head.prev = new
            self.head = new

        print("Song Added Successfully!")

    # 2. Add song at end
    def add_end(self, sid, name, artist, duration):
        new = Node(sid, name, artist, duration)

        if self.head is None:
            self.head = new
            self.current = new
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new
            new.prev = temp

        print("Song Added Successfully!")

    # 3. Delete song by ID
    def delete_song(self, sid):
        if self.head is None:
            print("Playlist is Empty!")
            return

        temp = self.head

        while temp is not None:
            if temp.sid == sid:

                if temp.prev is None:
                    self.head = temp.next
                else:
                    temp.prev.next = temp.next

                if temp.next is not None:
                    temp.next.prev = temp.prev

                if self.current == temp:
                    if temp.next is not None:
                        self.current = temp.next
                    else:
                        self.current = temp.prev

                print("Song Deleted Successfully!")
                return

            temp = temp.next

        print("Song Not Found!")

    # 4. Move to next song
    def next_song(self):
        if self.current is None:
            print("Playlist is Empty!")
        elif self.current.next is None:
            print("This is the Last Song!")
        else:
            self.current = self.current.next
            print("Current Song:", self.current.name)

    # 5. Move to previous song
    def previous_song(self):
        if self.current is None:
            print("Playlist is Empty!")
        elif self.current.prev is None:
            print("This is the First Song!")
        else:
            self.current = self.current.prev
            print("Current Song:", self.current.name)

    # 6. Display forward
    def display_forward(self):
        if self.head is None:
            print("Playlist is Empty!")
            return

        temp = self.head

        while temp is not None:
            print("\nSong ID:", temp.sid)
            print("Song Name:", temp.name)
            print("Artist:", temp.artist)
            print("Duration:", temp.duration)
            print("----------------------")

            temp = temp.next

    # 7. Display backward
    def display_backward(self):
        if self.head is None:
            print("Playlist is Empty!")
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        while temp is not None:
            print("\nSong ID:", temp.sid)
            print("Song Name:", temp.name)
            print("Artist:", temp.artist)
            print("Duration:", temp.duration)
            print("----------------------")

            temp = temp.prev

    # 8. Search song by ID
    def search_song(self, sid):
        if self.head is None:
            print("Playlist is Empty!")
            return

        temp = self.head

        while temp is not None:
            if temp.sid == sid:
                print("Song Found!")
                print("Song ID:", temp.sid)
                print("Song Name:", temp.name)
                print("Artist:", temp.artist)
                print("Duration:", temp.duration)
                return

            temp = temp.next

        print("Song Not Found!")


# Main program

d = DLL()

while True:
    print("\nMUSIC PLAYLIST MANAGEMENT")
    print("1. Add Song at Beginning")
    print("2. Add Song at End")
    print("3. Delete Song")
    print("4. Next Song")
    print("5. Previous Song")
    print("6. Display Forward")
    print("7. Display Backward")
    print("8. Search Song")
    print("9. Exit")

    ch = int(input("Enter Choice: "))

    if ch == 1:
        sid = int(input("Enter Song ID: "))
        name = input("Enter Song Name: ")
        artist = input("Enter Artist Name: ")
        duration = float(input("Enter Duration in Minutes: "))

        d.add_begin(sid, name, artist, duration)

    elif ch == 2:
        sid = int(input("Enter Song ID: "))
        name = input("Enter Song Name: ")
        artist = input("Enter Artist Name: ")
        duration = float(input("Enter Duration in Minutes: "))

        d.add_end(sid, name, artist, duration)

    elif ch == 3:
        sid = int(input("Enter Song ID to Delete: "))
        d.delete_song(sid)

    elif ch == 4:
        d.next_song()

    elif ch == 5:
        d.previous_song()

    elif ch == 6:
        d.display_forward()

    elif ch == 7:
        d.display_backward()

    elif ch == 8:
        sid = int(input("Enter Song ID to Search: "))
        d.search_song(sid)

    elif ch == 9:
        print("Program Stopped!")
        break

    else:
        print("Invalid Choice!")
