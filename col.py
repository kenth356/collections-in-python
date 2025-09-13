class lists:
    def __init__(self, lists):
        self.lists = lists

class sets:
    def __init__(self, sets):
        self.sets = sets

class tuples:
    def __init__(self, tuples):
        self.tuples = tuples

class dictionaries:
    def __init__(self, dictionaries):
        self.dictionaries = dictionaries

listHANDLING = []
setHANDLING = {}
tupleHANDLING = ()
dictionaryHANDLING = {}


def menu():
    while True:
        print("\nWhat type of collection do you want to alter?")
        print("1. Lists")
        print("2. Sets")
        print("3. Tuples")
        print("4. Dictionaries")
        print("5. None and just exit :D")
        try:
            choice = int(input("Enter: "))
        except ValueError:
            choice = -1
        
        match choice:
            case 1:
                lists()
            case 2:
                sets()
            case 3:
                tuples()
            case 4:
                dicts()
            case 5:
                justEXIT()
                return
            case _:
                for i in range(3):
                    print("\n[ENTER A VALID INPUT]")

def lists():
    while True:
        print("\nIn what way do you want to alter your list?")
        print("1. Input")
        print("2. Print")
        print("3. Remove")
        print("4. Go back to home")
        try:
            choice = int(input("Enter: "))
        except ValueError:
            choice = -1
        
        match choice:
            case 1:
                inputLIST()
            case 2:
                printLIST()
            case 3:
                removeLIST()
            case 4:
                break
            case _:
                for i in range(3):
                    print("\n[ENTER A VALID INPUT]")

def inputLIST():
    while True:
        print("\nIn what data type do you want to enter in your list?")
        print("1. String")
        print("2. Integer")
        print("3. Float / Double")
        print("4. Go Back")
        try:
            choice = int(input("Enter: "))
        except ValueError:
            choice = -1
        
        match choice:
            case 1:
                listSTR()
            case 2:
                listINT()
            case 3:
                listFLOAT()
            case 4:
                break
            case _:
                for i in range(3):
                    print("\n[ENTER A VALID INPUT]")

def listSTR():
    value = input("\nEnter string value: ")
    listed_value = lists(value)
    listHANDLING.append(listed_value)

def listINT():
    value = int(input("\nEnter integer value: "))
    listed_value = lists(value)
    listHANDLING.append(listed_value)

def listFLOAT():
    value = float(input("\nEnter float or double value: "))
    listed_value = lists(value)
    listHANDLING.append(listed_value)

def printLIST():
    while True:
        print("\nIn what way do you want to print your list?")
        print("1. One by one")
        print("2. Complete")
        print("3. Reversed")
        print("4. Sorted")
        print("5. Go back")
        try:
            choice = int(input("Enter: "))
        except ValueError:
            choice = -1
        
        match choice:
            case 1:
                if not listHANDLING:
                    print("\n[LIST IS EMPTY]")
                else:
                    for values in listHANDLING:
                        print(f"\n{values.lists}")
            case 2:
                if not listHANDLING:
                    print("\n[LIST IS EMPTY]")
                else:
                    print(f"\n{[values.lists for values in listHANDLING]}")
            case 3:
                revLIST()
            case 4:
                sortLIST()
            case 5:
                break
            case _:
                for i in range(3):
                    print("\n[ENTER A VALID INPUT]")

def revLIST():
    if not listHANDLING:
        print("\n[LIST IS EMPTY]")
    else:
        print("\nreversed in one by one or complete?")
        choice = input("Enter: ")
        if choice.lower().find("one"):
            for values in reversed(listHANDLING):
                print(f"\n{values.lists}")
        elif choice.lower() == "complete":
            print(f"\n{[values.lists for values in reversed(listHANDLING)]}")
        else:
            print("\n[ENTER A VALID INPUT]")

def sortLIST():
    if not listHANDLING:
        print("\n[LIST IS EMPTY]")
    else:
        print("\nsorted one by one or complete?")
        choice = input("Enter: ")
        if choice.lower().find("one"):
            for values in sorted(listHANDLING):
                print(f"\n{values.lists}")
        elif choice.lower() == "complete":
            print(f"\n{[values.lists for values in sorted(listHANDLING)]}")
        else:
            print("\n[ENTER A VALID INPUT]")