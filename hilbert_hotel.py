import time
import tracemalloc
tracemalloc.start()
class HilbertHotel:
    def __init__(self):
        self.rooms = set() 
        self.input_person=[]
        self.insert=[]
        self.added = 0

    def Cantor_Pairing(self, car_index, person_index):
        return (car_index + person_index) * (car_index + person_index + 1) // 2 + person_index

    def input_human(self,person):
        if self.added != 0:
            temp_sum=sum(self.input_person)
            self.input_person=[]
            if temp_sum != 0:
                self.input_person.append(temp_sum)
        if self.input_person == [] or self.input_person[0] == 0:
            self.input_person = []
        self.input_person=self.input_person+person
        self.input_person[0] += len(self.insert)
        self.insert = []

    def add_cars_from_array(self):
        people_array=self.input_person
        car_index = 1
        i = 0
        self.rooms.clear()
        n = len(people_array)
        while i < n:
            people = people_array[i]
            person_index = 1
            while person_index <= people:
                room_number = self.Cantor_Pairing(car_index, person_index)
                self.rooms.add((room_number, car_index, person_index))
                person_index += 1
            car_index += 1
            i += 1
        self.added += 1
        if len(self.rooms) == 0:
            self.added = 0

    def show_rooms(self):
        print(f"There are {len(self.rooms)} rooms in total")
        status = ""
        for room_number, car, person in sorted(self.rooms):
            if (self.added == 1 or (self.added > 1 and car > 1)) and car != 0:
                status = "คนใหม่"
            print(f"Room {room_number}: {"รถ" + str(car) if car != 0 else "from add manual"} {", คน" + str(person) + ' ' if person != 0 else ""}{status}")
            status = ""
    
    def search_rooms(self,room_number):
        search = [t for t in self.rooms if t[0] == room_number]
        if search == []:
            print(f"There is no room {room_number}")
        else:
            print(f"Found Room {room_number} from {"รถ" + str(search[0][1]) if search[0][1] != 0 else "add manual"} {", คน" + str(search[0][2]) + ' ' if search[0][2] != 0 else ""}")

    def insert_manual(self, room_number):
        existing_rooms = {r for r, _, _ in self.rooms}
        if room_number in existing_rooms:
            print("This room is full")
            return
        self.rooms.add((room_number, 0, 0))
        self.insert.append(room_number)
        print(f"Insert at room {room_number}")
        return
    
    def delete_manual(self, room_number):
        to_remove = {t for t in self.rooms if t[0] == room_number}
        if len(to_remove) == 0:
            print("No room to delete")
            return
        self.rooms -= to_remove
        if room_number in self.insert:
            self.insert.remove(room_number)
        print(f"Delete room {room_number}")
        if room_number not in self.insert:
            self.input_person[0] -= 1
        if len(self.rooms) == 0:
            self.added = 0

    def save_rooms_to_file(self, filename="rooms.txt"):
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"There are {len(self.rooms)} rooms in total\n")
            status = ""
            for room_number, car, person in sorted(self.rooms):
                if (self.added == 1 or (self.added > 1 and car > 1)) and car != 0:
                    status = "คนใหม่"
                f.write(f"Room {room_number}:  {'รถ' + str(car) if car != 0 else "from add manual" }  {', คน'+ str(person) if person!=0 else ''} {status}\n")
                status = ""
        print(f"Rooms saved to {filename}")

def main():
    hotel = HilbertHotel()
    print("Welcome to Hilbert Hotel CLI")
    print("Commands:")
    print("  add [list of people per car]  e.g. add 6 6 5")
    print("  insert [room_number]")
    print("  delete [room_number]")
    print("  search [room_number]")
    print("  file")
    print("  show")
    print("  exit")
    print("-" * 50)

    while True:
        cmd = input("> ").strip().split()
        if not cmd:
            continue

        command = cmd[0].lower()
        start_time = time.perf_counter()

        if command == "add":
            if len(cmd) < 2:
                print("Usage: add [list of people per car]  e.g. add 6 6 5")
                continue
            try:
                numbers = list(map(int, cmd[1:]))
                hotel.input_human(numbers)
                hotel.add_cars_from_array()
                print(f" Added {numbers}")
            except ValueError:
                print("Please input valid integers.")
        elif command == "insert":
            if len(cmd) != 2:
                print("Usage: insert [room_number]")
                continue
            room = int(cmd[1])
            hotel.insert_manual(room)
        elif command == "delete":
            if len(cmd) != 2:
                print("Usage: delete [room_number]")
                continue
            room = int(cmd[1])
            hotel.delete_manual(room)
        elif command == "search":
            if len(cmd) != 2:
                print("Usage: search [room_number]")
                continue
            room = int(cmd[1])
            hotel.search_rooms(room)
        elif command == "show":
            hotel.show_rooms()
        elif command == "file":
            filename = cmd[1] if len(cmd) > 1 else "rooms.txt"
            hotel.save_rooms_to_file(filename)
        elif command == "exit":
            print("Goodbye!")
            break
        else:
            print("Unknown command.")

        end_time = time.perf_counter()
        clock = end_time - start_time
        current,data = tracemalloc.get_traced_memory()
        print(f" Time: {clock:.6f}s |  Memory: {current / 1024 / 1024:.2f} MB")
        print("-" * 50)

main()