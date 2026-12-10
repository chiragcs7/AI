
def vacuum_cleaner(rooms):
    position = 0

    while any(rooms):
        # Check and clean the current room
        if rooms[position] == 1:
            print("Room", position + 1, "is dirty. Cleaning...")
            rooms[position] = 0

        # Move to the left if dirty
        if position > 0 and rooms[position - 1] == 1:
            position -= 1
            print("Moving to room", position + 1)

        # Otherwise, move to the right if dirty
        elif position < len(rooms) - 1 and rooms[position + 1] == 1:
            position += 1
            print("Moving to room", position + 1)

        else:
            # Find another dirty room
            for i in range(len(rooms)):
                if rooms[i] == 1:
                    position = i
                    print("Moving to room", position + 1)
                    break

    print("\nAll rooms are clean!")
    print("Final status:", rooms)


# Get number of rooms
n = int(input("Enter number of rooms: "))

rooms = []
for i in range(n):
    value = int(input("Enter room status (0=Clean, 1=Dirty): "))
    rooms.append(value)

vacuum_cleaner(rooms)
