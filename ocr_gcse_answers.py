# ============================================================
# OCR GCSE Computer Science - Past Paper Coding Answers
# Papers: June 2022, June 2023, June 2024 (Paper 2)
# ============================================================
# HOW TO READ THIS FILE:
#   - Runnable Python code gives the actual working answer
#   - Lines marked  # OCR PSEUDOCODE:  show the exact OCR style
#   - Step-by-step comments explain the thinking
#   - To run a function, un-comment the call at the bottom of its section
# ============================================================

import random   # needed for random numbers (2023 Q5c)


# ============================================================
# JUNE 2022  Q1(b)  [1 mark]
# Write pseudocode to increment the variable 'score' by one.
# ============================================================

# OCR PSEUDOCODE:
#   score = score + 1

score = 10          # example starting value
score = score + 1   # read the current value, add 1, store it back
# You will also see this written as:  score += 1


# ============================================================
# JUNE 2022  Q4(c)  [6 marks]
# Write an algorithm to:
#   • ask how many numbers the user wants to enter
#   • take that many numbers as input (using a loop)
#   • output the total
#   • output the average
# ============================================================

# OCR PSEUDOCODE:
#   quantity = int(input("How many numbers?"))
#   total = 0
#   for i = 1 to quantity
#       number = float(input("Enter a number"))
#       total = total + number
#   next i
#   print("Total: " + str(total))
#   average = total / quantity
#   print("Average: " + str(average))

def q2022_4c():
    # Step 1 – find out how many numbers the user wants
    quantity = int(input("How many numbers do you want to enter? "))

    total = 0   # running total starts at zero

    # Step 2 – loop exactly 'quantity' times collecting one number each time
    for i in range(quantity):
        number = float(input("Enter a number: "))
        total = total + number      # keep adding to the running total

    # Step 3 – output total
    print("Total:", total)

    # Step 4 – calculate and output the average (total ÷ how many numbers)
    average = total / quantity
    print("Average:", average)

# q2022_4c()      # <-- uncomment this line to run


# ============================================================
# JUNE 2022  Q5(b)(i)  [5 marks]
# Complete the program to VALIDATE a hotel booking.
# Rules:
#   • firstName AND surname must not be empty
#   • room must be "basic" or "premium"
#   • nights must be between 1 and 5 inclusive
# Output "ALLOWED" if all valid, "NOT ALLOWED" if anything fails.
# ============================================================

# OCR PSEUDOCODE:
#   firstName = input("Enter a first name")
#   surname   = input("Enter a surname")
#   room      = input("Enter basic or premium")
#   nights    = int(input("Enter between 1 and 5 nights"))
#   stayComplete = False
#
#   if firstName != "" AND surname != "" AND
#      (room == "basic" OR room == "premium") AND
#      nights >= 1 AND nights <= 5 then
#       print("ALLOWED")
#   else
#       print("NOT ALLOWED")
#   endif

def q2022_5b_i():
    firstName    = input("Enter a first name: ")
    surname      = input("Enter a surname: ")
    room         = input("Enter basic or premium: ")
    nights       = int(input("Enter between 1 and 5 nights: "))
    stayComplete = False                # not used for validation but set as required

    # All four conditions must be True at the same time
    if (firstName != ""                             # name not blank
            and surname != ""                       # surname not blank
            and (room == "basic" or room == "premium")  # valid room type
            and nights >= 1 and nights <= 5):       # nights in valid range
        print("ALLOWED")
    else:
        print("NOT ALLOWED")

# q2022_5b_i()   # <-- uncomment to run


# ============================================================
# JUNE 2022  Q5(c)(i)  [4 marks]
# Create function newPrice(nights, room) that returns the
# total cost to stay.
# Prices: basic = £60/night,  premium = £80/night
# ============================================================

# OCR PSEUDOCODE:
#   function newPrice(nights, room)
#       if room == "basic" then
#           price = nights * 60
#       else
#           price = nights * 80
#       endif
#       return price
#   endfunction

def newPrice(nights, room):
    if room == "basic":
        price = nights * 60     # £60 per night for basic
    else:
        price = nights * 80     # £80 per night for premium
    return price                # send the calculated price back


# ============================================================
# JUNE 2022  Q5(c)(ii)  [3 marks]
# Use newPrice() to output the price of a Premium room for 5 nights.
# ============================================================

# OCR PSEUDOCODE:
#   result = newPrice(5, "premium")
#   print("Price: £" + str(result))

result = newPrice(5, "premium")     # call the function with our specific values
print("2022 Q5c(ii) – Price for 5 nights in Premium: £" + str(result))
# Expected answer: £400  (5 × 80)


# ============================================================
# JUNE 2022  Q5(e)  [6 marks]
# Hotel car park: £4/hour, electric cars pay £2/hour
# Algorithm to:
#   • input hours parked and whether car is electric
#   • calculate and output the total price
#   • keep repeating until the user enters 0 hours
# ============================================================

# OCR PSEUDOCODE:
#   hours = int(input("Enter hours parked (0 to quit)"))
#   while hours != 0
#       electric = input("Is your car electric? yes/no")
#       if electric == "yes" then
#           price = hours * 2
#       else
#           price = hours * 4
#       endif
#       print("Total price: £" + str(price))
#       hours = int(input("Enter hours parked (0 to quit)"))
#   endwhile

def q2022_5e():
    hours = int(input("Enter number of hours parked (0 to quit): "))

    # Repeat until the user enters 0 to stop
    while hours != 0:
        electric = input("Is your car electric? (yes/no): ")

        if electric == "yes":
            price = hours * 2   # half price for electric cars
        else:
            price = hours * 4   # standard rate for non-electric

        print("Total price: £" + str(price))

        # Ask again at the end of the loop body
        hours = int(input("Enter number of hours parked (0 to quit): "))

# q2022_5e()     # <-- uncomment to run


# ============================================================
# JUNE 2023  Q1(b)  [1 mark]
# Write pseudocode to add num1 and num2, store result in 'total'
# ============================================================

# OCR PSEUDOCODE:
#   total = num1 + num2

num1 = 5
num2 = 3
total = num1 + num2     # simply add the two variables and store in total


# ============================================================
# JUNE 2023  Q5(c)  [6 marks]
# Write an algorithm for the adding game:
#   • 3 questions total
#   • each question: add two random numbers from 1–10 inclusive
#   • correct answer = +1 to score
#   • display final score at the end
# ============================================================

# OCR PSEUDOCODE:
#   score = 0
#   for i = 1 to 3
#       num1   = random(1, 10)
#       num2   = random(1, 10)
#       answer = int(input("What is " + str(num1) + " + " + str(num2) + "?"))
#       if answer == num1 + num2 then
#           score = score + 1
#       endif
#   next i
#   print("Your score is: " + str(score))

def q2023_5c():
    score = 0   # player starts with no points

    for i in range(3):      # exactly 3 questions
        num1 = random.randint(1, 10)    # random whole number 1–10
        num2 = random.randint(1, 10)

        # Ask the player the question
        answer = int(input("What is " + str(num1) + " + " + str(num2) + "? "))

        # Check the answer
        if answer == num1 + num2:
            score = score + 1   # correct – award a point

    print("Your final score: " + str(score) + " out of 3")

# q2023_5c()     # <-- uncomment to run


# ============================================================
# JUNE 2023  Q6(b)  [4 marks]
# Write a program that sounds the alarm when:
#   SystemArmed is True  AND
#   at least one of DoorSensorActive / WindowSensorActive is True
# (calls the pre-written procedure SoundAlarm())
# ============================================================

# OCR PSEUDOCODE:
#   if SystemArmed == True AND
#      (DoorSensorActive == True OR WindowSensorActive == True) then
#       SoundAlarm()
#   endif

def SoundAlarm():
    # Pre-written procedure – just prints for demonstration
    print("*** ALARM SOUNDING ***")

def q2023_6b(SystemArmed, DoorSensorActive, WindowSensorActive):
    # The alarm only sounds if the system is armed AND
    # at least one sensor has been triggered
    if SystemArmed == True and (DoorSensorActive == True or WindowSensorActive == True):
        SoundAlarm()

# Quick tests:
# q2023_6b(True, False, True)    # should sound  – system armed, window triggered
# q2023_6b(False, True, True)    # should NOT sound – system is not armed
# q2023_6b(True, False, False)   # should NOT sound – armed but no sensors triggered


# ============================================================
# JUNE 2023  Q6(e)  [6 marks]
# Write procedure SaveLogs(data, filename) that:
#   • takes a string of log data as a parameter
#   • takes the filename as a parameter
#   • writes the string to that file
# ============================================================

# OCR PSEUDOCODE:
#   procedure SaveLogs(data, filename)
#       myFile = openWrite(filename)
#       myFile.writeLine(data)
#       myFile.close()
#   endprocedure

def SaveLogs(data, filename):
    # Open the file in write mode ("w" overwrites any existing content)
    myFile = open(filename, "w")
    myFile.write(data + "\n")   # write the data and a newline at the end
    myFile.close()              # always close the file when done

# Example:
# SaveLogs("WS2,Window,38", "sensor_log.txt")


# ============================================================
# JUNE 2023  Q6(f)(ii)  [6 marks]
# The event log is stored in a 2D string array arrayEvents.
# Columns: [0]=Date  [1]=SensorID  [2]=SensorType  [3]=Length
#
# Write a program to:
#   • ask the user to enter a date
#   • total the seconds sensors were active on that date
#   • output the total in a message including the date
# ============================================================

# OCR PSEUDOCODE:
#   dateInput    = input("Enter a date (DD/MM/YYYY):")
#   totalSeconds = 0
#   for i = 0 to arrayEvents.length - 1
#       if arrayEvents[i, 0] == dateInput then
#           totalSeconds = totalSeconds + int(arrayEvents[i, 3])
#       endif
#   next i
#   print("Sensors were activated for " + str(totalSeconds) +
#         " seconds on " + dateInput)

def q2023_6f_ii():
    # The 2D array – every element is a string (as the question specifies)
    # Length (column 3) is stored as a string, so we must convert to int when adding
    arrayEvents = [
        ["05/02/2023", "WS2", "Window", "38"],
        ["05/02/2023", "MS1", "Motion",  "2"],
        ["06/02/2023", "DS3", "Door",    "1"],
        ["06/02/2023", "MS2", "Motion",  "3"],
        ["06/02/2023", "MS1", "Motion",  "2"],
        ["07/02/2023", "WS1", "Window", "24"],
        ["07/02/2023", "DS1", "Door",    "1"],
    ]

    dateInput    = input("Enter a date (DD/MM/YYYY): ")
    totalSeconds = 0    # total starts at zero

    # Check every row in the array
    for i in range(len(arrayEvents)):
        if arrayEvents[i][0] == dateInput:          # column 0 is the date
            # column 3 is the duration – stored as string, convert to int first
            totalSeconds = totalSeconds + int(arrayEvents[i][3])

    # Output the result in the required format
    print("Sensors were activated for " + str(totalSeconds) +
          " seconds on " + dateInput)
    # e.g. "Sensors were activated for 40 seconds on 05/02/2023"

# q2023_6f_ii()  # <-- uncomment to run


# ============================================================
# JUNE 2024  Q6(b)  [3 marks]
# Write pseudocode to:
#   • store "Hello" in word1
#   • store "Everyone" in word2
#   • concatenate them into message → "HelloEveryone"
# ============================================================

# OCR PSEUDOCODE:
#   word1   = "Hello"
#   word2   = "Everyone"
#   message = word1 + word2

word1   = "Hello"
word2   = "Everyone"
message = word1 + word2     # + joins strings (concatenation)
print("2024 Q6b – message:", message)   # HelloEveryone


# ============================================================
# JUNE 2024  Q8(b)  [6 marks]
# Complete function moveCharacter(direction, position):
#   • "left"  → subtract 5 from position
#   • "right" → add 5 to position
#   • if new position < 1   → set to 1   (lower boundary)
#   • if new position > 512 → set to 512 (upper boundary)
#   • return the (clamped) new position
# ============================================================

# OCR PSEUDOCODE:
#   function moveCharacter(direction, position)
#       if direction == "left" then
#           position = position - 5
#       else
#           position = position + 5
#       endif
#       if position < 1 then
#           position = 1
#       endif
#       if position > 512 then
#           position = 512
#       endif
#       return position
#   endfunction

def moveCharacter(direction, position):
    # Move the character based on direction
    if direction == "left":
        position = position - 5     # move left = decrease position
    else:
        position = position + 5     # move right = increase position

    # If the position went below 1 (off the left edge), set it back to 1
    if position < 1:
        position = 1

    # If the position went above 512 (off the right edge), set it back to 512
    if position > 512:
        position = 512

    return position     # give the corrected position back

# Quick tests:
# print(moveCharacter("left",  3))    # 3-5 = -2  → clamped to 1
# print(moveCharacter("right", 510))  # 510+5=515 → clamped to 512
# print(moveCharacter("left",  50))   # 50-5 = 45  → 45 (within bounds)


# ============================================================
# JUNE 2024  Q9(a)(ii)  [4 marks]
# Complete the linearSearch function:
#   • takes a student name as parameter
#   • searches the global array theTeam
#   • returns True if found, False if not found
# ============================================================

# OCR PSEUDOCODE:
#   function linearSearch(studentName)
#       for count = 0 to theTeam.length - 1
#           if theTeam[count] == studentName then
#               return True
#           endif
#       next count
#       return False
#   endfunction

theTeam = ["Ali", "Eve", "Ling", "Nina", "Sarah", "Tom"]   # global array

def linearSearch(studentName):
    # Go through the array one element at a time (that is what LINEAR means)
    for count in range(len(theTeam)):
        if theTeam[count] == studentName:   # found a match?
            return True                      # yes,stop immediately and return True

    # If we finish the loop without finding it, it isn't in the array
    return False

# Quick tests:
# print(linearSearch("Nina"))     # True
# print(linearSearch("Jake"))     # False


# ============================================================
# JUNE 2024  Q9(c)(i)  [4 marks]
# Write an algorithm to validate a high jump height.
# Height must be between 40.0 and 180.0 cm INCLUSIVE.
# Output "VALID" or "NOT VALID"
# ============================================================

# OCR PSEUDOCODE:
#   height = float(input("Enter height jumped in cm:"))
#   if height >= 40.0 AND height <= 180.0 then
#       print("VALID")
#   else
#       print("NOT VALID")
#   endif

def q2024_9c_i():
    height = float(input("Enter height jumped in cm: "))

    # Both conditions must be true (between 40 AND no more than 180)
    if height >= 40.0 and height <= 180.0:
        print("VALID")
    else:
        print("NOT VALID")

# q2024_9c_i()   # <-- uncomment to run

# TEST DATA TABLE (from Q9(c)(ii)):
# ┌─────────────────┬──────────────────┬─────────────────┐
# │ Test data (cm)  │ Type of test     │ Expected output │
# ├─────────────────┼──────────────────┼─────────────────┤
# │ 100.0           │ Normal           │ "VALID"         │
# │ 40.0  or 180.0  │ Boundary         │ "VALID"         │
# │ 200.0 or -5.0   │ Erroneous/Invalid│ "NOT VALID"     │
# └─────────────────┴──────────────────┴─────────────────┘


# ============================================================
# JUNE 2024  Q9(f)  [6 marks]
# Write algorithm to find the winning (highest scoring) team:
#   • prompt for team name and score (enter "stop" to finish)
#   • keep repeating until "stop" is entered
#   • track which team has the highest score
#   • output the winning team name and their score
# ============================================================

# OCR PSEUDOCODE:
#   winningTeam  = ""
#   highestScore = 0
#   teamName     = input("Enter team name (or stop):")
#   while teamName != "stop"
#       score = int(input("Enter score for " + teamName + ":"))
#       if score > highestScore then
#           highestScore = score
#           winningTeam  = teamName
#       endif
#       teamName = input("Enter team name (or stop):")
#   endwhile
#   print("The winning team is " + winningTeam +
#         " with " + str(highestScore) + " points!")

def q2024_9f():
    winningTeam  = ""   # will hold the name of the leader
    highestScore = 0    # tracks the best score seen so far

    # Get the first team name before entering the loop
    teamName = input("Enter team name (or 'stop' to finish): ")

    while teamName != "stop":
        score = int(input("Enter score for " + teamName + ": "))

        # Is this the best score so far?
        if score > highestScore:
            highestScore = score    # new best score
            winningTeam  = teamName # this team is now in the lead

        # Ask for the next team at the end of the loop body
        teamName = input("Enter team name (or 'stop' to finish): ")

    # After the loop, announce the winner
    print("The winning team is " + winningTeam +
          " with " + str(highestScore) + " points!")

# q2024_9f()     # <-- uncomment to run


# ============================================================
# FILE HANDLING – PRACTICE QUESTION 1
# Write a program to write three lines of text to a file called
# "notes.txt", then read the file back and print each line.
# ============================================================

# OCR PSEUDOCODE – WRITING:
#   myFile = openWrite("notes.txt")
#   myFile.writeLine("Line one")
#   myFile.writeLine("Line two")
#   myFile.writeLine("Line three")
#   myFile.close()
#
# OCR PSEUDOCODE – READING:
#   myFile = openRead("notes.txt")
#   print(myFile.readLine())
#   print(myFile.readLine())
#   print(myFile.readLine())
#   myFile.close()

def fh_write_then_read():
    # --- WRITE ---
    myFile = open("notes.txt", "w")   # "w" = write mode, creates the file if it doesn't exist
    myFile.write("Line one\n")        # \n moves to the next line (like pressing Enter)
    myFile.write("Line two\n")
    myFile.write("Line three\n")
    myFile.close()                    # always close the file when you are done with it

    # --- READ ---
    myFile = open("notes.txt", "r")   # "r" = read mode
    print(myFile.readline())          # reads one line at a time
    print(myFile.readline())
    print(myFile.readline())
    myFile.close()

# fh_write_then_read()   # <-- uncomment to run


# ============================================================
# FILE HANDLING – PRACTICE QUESTION 2
# Write a procedure that takes a filename and prints every line
# in that file, reading until the end of the file.
# (In the exam you may be told to use a loop to read all lines.)
# ============================================================

# OCR PSEUDOCODE:
#   procedure printAllLines(filename)
#       myFile = openRead(filename)
#       line = myFile.readLine()
#       while line != ""
#           print(line)
#           line = myFile.readLine()
#       endwhile
#       myFile.close()
#   endprocedure

def printAllLines(filename):
    myFile = open(filename, "r")
    line = myFile.readline()          # read the first line before the loop starts

    while line != "":                 # an empty string means we have reached the end of the file
        print(line, end="")           # end="" stops Python adding an extra blank line
        line = myFile.readline()      # read the next line ready for the next pass of the loop

    myFile.close()

# Example (run fh_write_then_read() first to create the file):
# printAllLines("notes.txt")


# ============================================================
# FILE HANDLING – PRACTICE QUESTION 3
# Write a procedure that takes a list of names and saves each
# name on its own line in a file called "names.txt".
# Then write a function that reads the file and returns the names
# as a list.
# ============================================================

# OCR PSEUDOCODE – SAVING:
#   procedure saveNames(names)
#       myFile = openWrite("names.txt")
#       for i = 0 to names.length - 1
#           myFile.writeLine(names[i])
#       next i
#       myFile.close()
#   endprocedure
#
# OCR PSEUDOCODE – LOADING:
#   function loadNames()
#       names = []
#       myFile = openRead("names.txt")
#       line = myFile.readLine()
#       while line != ""
#           names = names + [line]
#           line = myFile.readLine()
#       endwhile
#       myFile.close()
#       return names
#   endfunction

def saveNames(names):
    myFile = open("names.txt", "w")
    for i in range(len(names)):       # go through every name in the list
        myFile.write(names[i] + "\n") # write the name then move to the next line
    myFile.close()

def loadNames():
    names = []                        # start with an empty list
    myFile = open("names.txt", "r")
    line = myFile.readline()

    while line != "":
        names.append(line.strip())    # .strip() removes the \n at the end of each line
        line = myFile.readline()

    myFile.close()
    return names                      # send the list back

# Example:
# saveNames(["Ali", "Eve", "Ling", "Nina"])
# print(loadNames())    # should print ['Ali', 'Eve', 'Ling', 'Nina']


# ============================================================
# FILE HANDLING – PRACTICE QUESTION 4
# Write a program that asks the user to enter scores one at a
# time (enter -1 to stop), saves them to "scores.txt", then
# reads the file back and prints the highest score.
# ============================================================

# OCR PSEUDOCODE – WRITING:
#   myFile = openWrite("scores.txt")
#   score = int(input("Enter a score (-1 to stop):"))
#   while score != -1
#       myFile.writeLine(str(score))
#       score = int(input("Enter a score (-1 to stop):"))
#   endwhile
#   myFile.close()
#
# OCR PSEUDOCODE – FINDING THE HIGHEST:
#   myFile = openRead("scores.txt")
#   highest = 0
#   line = myFile.readLine()
#   while line != ""
#       if int(line) > highest then
#           highest = int(line)
#       endif
#       line = myFile.readLine()
#   endwhile
#   myFile.close()
#   print("Highest score: " + str(highest))

def fh_scores():
    # --- WRITE scores to file ---
    myFile = open("scores.txt", "w")
    score = int(input("Enter a score (-1 to stop): "))

    while score != -1:
        myFile.write(str(score) + "\n")   # save the score as text on its own line
        score = int(input("Enter a score (-1 to stop): "))

    myFile.close()

    # --- READ back and find the highest ---
    myFile = open("scores.txt", "r")
    highest = 0
    line = myFile.readline()

    while line != "":
        if int(line) > highest:           # convert the text back to a number to compare
            highest = int(line)
        line = myFile.readline()

    myFile.close()
    print("Highest score:", highest)

# fh_scores()    # <-- uncomment to run


# ============================================================
# END OF FILE
# ============================================================
# Quick reference – OCR Pseudocode cheat sheet:
#
#  Variables:       x = 5          name = "Bob"
#  Input:           x = input("prompt")
#  Output:          print("hello")
#  Casting:         int("3")  str(3)  float("3.14")
#  Count loop:      for i = 0 to 7 ... next i
#  While loop:      while condition ... endwhile
#  Do-until loop:   do ... until condition
#  If:              if ... then ... elseif ... else ... endif
#  Switch:          switch x: case 1: ... default: ... endswitch
#  Function:        function name(param) ... return value ... endfunction
#  Procedure:       procedure name(param) ... endprocedure
#  Array:           array names[5]   names[0] = "Ali"
#  2D Array:        array board[8,8] board[0,0] = "rook"
#  String length:   name.length
#  Substring:       name.subString(start, numChars)
#  File read:       f = openRead("x.txt")  f.readLine()  f.close()
#  File write:      f = openWrite("x.txt") f.writeLine(data) f.close()
#  Comment:         // this is a comment
#  Arithmetic:      + - * /   MOD (remainder)   DIV (integer divide)  ^ (power)
#  Comparison:      == != < <= > >=
#  Logical:         AND  OR  NOT
# ============================================================
