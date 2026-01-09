import random, os

def gameLoop():
  gameBoard = [
           "    A  |  B  |  C  ", 
           "   _______________ ",
           "       |     |     ",
           "1|     |     |     ",
           "  -----|-----|-----",
           "       |     |     ",
           "2|     |     |     ",
           "  -----|-----|-----",
           "3|     |     |     ",
           "       |     |     "
            ]
  for gameboard in gameBoard:
    print(gameboard)

def userChoice():
  getUserChoice = input("Please enter your choice where you want to put choice in like [1a, 2C]: \n> ").strip().upper()
  return getUserChoice

def compChoice():
  row = ["A","B","C"]
  column = ["1","2","3"]

  genCompChoice = random.choice(column) +  random.choice(row)
  return genCompChoice

def playGame():
  gameLoop()
  should_exit = False
  while should_exit != True:
    getCompChoice = compChoice()
    getUserChoice = userChoice()
    if getUserChoice == "QUIT":
      should_exit = exitGame()
      os.remove(file)
      break
    with open("gameData.txt", "a") as file:
        file.write(f"Comp: {getCompChoice}, User: {getUserChoice}\n")
        print("Saved move to file.")
    drawChoiceCondition(getUserChoice, getCompChoice)
  return getUserChoice, getCompChoice

def drawChoiceCondition(getUserChoice, getCompChoice):
  if  getUserChoice == getCompChoice:
    print("You Can't Enter this choice")

def checkAllChoice():
  filePath = "gameData.txt"
  if os.path.exists(filePath):
    print(f"File Exist at - {os.path.realpath(filePath)}")
  else:
    with open("gameData.txt", "a") as file:
      print(f"File Created as {file}")
  playGame()

def exitGame():
  print("Exiting...")
  return True
checkAllChoice()