# Your list manager should, at a minimum, be able to read from a file to populate the list,
# add items, remove items, edit items, move items, and save the list to a file. 

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# HELPER FUNCTIONS AND IMPORTS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def loadList(fileName):
    try:
        with open(fileName, "r") as loadFile:
            loadedList = loadFile.readlines()
            for idx in range(len(loadedList)):
                loadedList[idx] = loadedList[idx].replace("\n", "")
    except FileNotFoundError:
        loadedList = []
    return loadedList


def saveList(fileName, listToSave):
    with open(fileName, "w") as saveFile:
        for idx in range(len(listToSave)):
            if idx == len(listToSave) - 1:
                saveFile.write(listToSave[idx])
            else:
                item = f"{listToSave[idx]}\n"
                saveFile.write(item)


def printOptions():
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")
    print("             LIST MANAGER - OPTIONS")
    print("")
    print("                1. View List")
    print("                2. Add Item(s)")
    print("                3. Remove Item(s)")
    print("                4. Edit Item(s)")
    print("                5. Move Item(s)")
    print("                6. Exit")
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")


def printList(listIn):
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")
    print("                   GROCERIES")
    print("")
    if len(listIn) == 0:
        print("              The list is empty!")
    else:
        for idx in range(len(listIn)):
            print(f"               {idx+1}. {listIn[idx]}")
    print("")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("")


def addItems(fileName, listIn):
    addMore = True
    while addMore:
        printList(listIn)
        print("Enter item to add")
        toAdd = input(" --> ")
        if toAdd.lower() in ["no", "n", "exit", "quit"]:
            addMore = False
        else:
            listIn.append(toAdd)
    saveList(fileName, listIn)


def removeItems(fileName, listIn):
    removeMore = True
    while removeMore:
        validRemove = False
        while not validRemove:
            printList(listIn)
            print("Enter item to remove or idx of item")
            toRemove = input(" --> ").lower()
            try:
                toRemove = int(toRemove) - 1
                if toRemove in range(len(listIn)):
                    listIn.pop(toRemove)
                    validRemove = True
            except ValueError:
                if toRemove in listIn:
                    listIn.remove(toRemove)
                    validRemove = True
                elif toRemove in ["quit", "exit"]:
                    validRemove = True
                    removeMore = False
            if not validRemove:
                print("")
                print("Invalid option - please choose again!")
    saveList(fileName, listIn)


def editItems(fileName, listIn):
    saveList(fileName, listIn)


def moveItems(fileName, listIn):
    saveList(fileName, listIn)


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    appOn = True
    saveFile = "groceries.txt"
    while appOn:
        groceries = loadList(saveFile)
        printOptions()
        userChoice = input(" --> ").lower()

        if userChoice in ["1", "1." "1 view list", "1. view list", "view list", "view"]:
            printList(groceries)
        elif userChoice in ["2", "2.", "2 add items", "2 add item", "2. add items", "2. add item", "add items", "add item", "add"]:
            addItems(saveFile, groceries)
        elif userChoice in ["3", "3.", "3 remove items", "3 remove item", "3. remove items", "3. remove item", "remove items", "remove item", "remove"]:
            removeItems(saveFile, groceries)
        elif userChoice in ["4", "4.", "4 edit items", "4 edit item", "4. edit items", "4. edit item", "edit items", "edit item", "edit"]:
            editItems(saveFile, groceries)
        elif userChoice in ["5", "5.", "5 move items", "5 move item", "5. move items", "5. move item", "move items", "move item", "move"]:
            moveItems(saveFile, groceries)
        elif userChoice in ["6", "6.", "6 exit", "6. exit", "exit", "quit", "off"]:
            appOn = False
        else:
            print("Invalid choice - choose again!")


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()
