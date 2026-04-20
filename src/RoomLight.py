import random

class RoomLightController:
    def __init__(self):
        self.id = int(random.random() * 100000) # Id for listing purposes
        self.poweredPins = []                   # Get which lights are on from powered pins
        for i in range(8):                      # 8 pins free to attach a light to controller pin
            if random.random() <= 0.5:          # Randomize which lights are on for prototype purposes
                self.poweredPins.append(i)

        
#Each floor has one gateway
class Gateway:
    def __init__(self):
        self.id = int(random.random() * 100000) # Id for listing purposes
        self.controllers = []                   # List of controllers connected to gateway
        self.controllersByLightNames = []       # List of which lights are on in a room.
        print("Controllers:")
        for roomNumber in range(12):            # Initialize a controller for each room (12) on a floor
            rlc = RoomLightController()
            self.controllers.append([rlc.id, rlc.poweredPins])
            self.controllersByLightNames.append([self.parseNamesFromPins(roomNumber, rlc)])
            print(f"id: {rlc.id} - connected pins: {rlc.poweredPins}")
        print("Connected to gateway.\n")


# Parse which lights are on from pins of a controller to help user to comprehend the data.
# REQ-ID 13: Pressing a module number in client when logged in shows data formatted so that it can be comprehended under 10 seconds.
    def parseNamesFromPins(self, roomNumber, rlc: RoomLightController):
        helperList = []
        helperList.append("Room: " + str(roomNumber + 1))
        helperList.append("Id: " + str(rlc.id))
        for pin in rlc.poweredPins:
            if pin == 1:
                helperList.append("Entry Light")
            elif pin == 2:
                helperList.append("Main Light")
            elif pin == 3:
                helperList.append("Bed frame light")
            elif pin == 4:
                helperList.append("Window aperture light")
            elif pin == 5:
                helperList.append("Nighstand light left")
            elif pin == 6:
                helperList.append("Nightstand light right")
            elif pin == 7:
                helperList.append("Bathroom Light")
            elif pin == 0:
                helperList.append("Bathroom mirror light")
        return helperList


            

# Each floor has one gateway
class Floor:
    floorNumber: int
    gateway: Gateway

    def __init__(self, floorNumber): # If floor is put to application, a gateway is initialized as well
        print(f"Gateway installed on floor {floorNumber}.")
        self.floorNumber = floorNumber
        self.gateway = Gateway()

# One server required
class Server:
    floors: list[Floor]
    def __init__(self):
        self.floors = []

    def getLogFromController(self, floorNumber, roomNumber): # Search certain controller by floor and room number from a 
                                                             # list of controllers of a floor and printout lights which are on in it.
        indexOfRoom = 1
        for floor in self.floors:
            if floor.floorNumber == floorNumber:
                for controller in floor.gateway.controllersByLightNames:
                    if indexOfRoom == roomNumber:
                        print(controller)
                    indexOfRoom += 1
            else:
                print(f"No connections in room {roomNumber} on floor {floorNumber}.\n")
        if len(self.floors) == 0:
            print(f"No connections in floor {floorNumber}\n")


    def getListofControllers(self, floorNumber): # Get list of controllers on a certain floor and printout the controllers and which
        for floor in self.floors:                # lights are on in them.
            if floor.floorNumber == floorNumber:
                print(f"Controllers on floor {floorNumber}:")
                for controller in floor.gateway.controllersByLightNames:
                    print(controller)
            else:
                print(f"No connections in floor {floorNumber}\n")
        if len(self.floors) == 0:
            print(f"No connections in floor {floorNumber}\n")

    def connectGatewayByFloorNum(self, floorNumber: int): # Initialize a floor and gateway to application
        floor = Floor(floorNumber)
        self.floors.append(floor)

    
class UI:
    def login(): # REQ-ID 12 and 13 presume authentication
        print("You have logged in.")
        return True
    
    def showOptions():
        print("Options:")
        print("1. Show all powered RoomLightControllers by floor number")
        print("2. Connect a floor to server.")
        print("3. Show powered lights of a RoomLightController by floor and room numbers.")
        print("4. Exit program.")

    def chooseOption(server: Server): # Server as parameter to get on hold of functionalities of application's server
        answer = -1
        
        while answer != 4:
            answer = int(input("Choose option: "))
            if answer == 1:
                floorNumber = int(input("Insert floor number: "))
                print("")
                server.getListofControllers(floorNumber)
            elif answer == 2:
                floorNumber = int(input("Insert floor number: "))
                print("")
                server.connectGatewayByFloorNum(floorNumber)
            elif answer == 3:
                floorNumber = int(input("Insert floor number: "))
                roomNumber = int(input("Insert room number: "))
                print("")
                server.getLogFromController(floorNumber, roomNumber) # REQ-ID 03: With RoomLight monitor client, it is visible which
            elif answer == 4:                                        # RoomLight modules and which lights in those modules are powered on.
                print("Exiting program..")
                break
            UI.showOptions()

        



def main():

    isLoggedIn = UI.login() # Minimal login functionality, prototype purposes
    if isLoggedIn:          # REQ-ID 12: Pressing a module number in client when logged in shows data that the controller has logged
        server = Server()
        UI.showOptions()
        UI.chooseOption(server)
    return

main()