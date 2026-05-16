import random as r
import time as t

print("Choose that you want to play")
print()

print('''
1 == Addition Game
2 == Multiplication Game
''')
print()
t.sleep(1)

choice_play = int(input("Enter your choice : "))
print()

# Addition
if choice_play == 1:

  print("Welcome to the addition game ")
  print()
  print("Please choose the level of the game")
  print()
  print('''
    1 == Easy level
    2 == Medium level
    3 == Difficult level
    4 == Extreme difficult level
    ''')
  print()
  t.sleep(2)

  choice_level = int(input("Enter your choice : "))
  print()
  t.sleep(1)

  # Easy level
  if choice_level == 1:

    print("You have choosen Easy level")
    print()

    play_time = int(input("Enter number of time you want to play : "))
    print()
    print("Let's Begin")
    print()
    t.sleep(2)

    score = 0

    for i in range(play_time):

      num_1 = r.randint(10, 99)
      num_2 = r.randint(10, 99)

      print("Your 1 number is : ", num_1)
      print()
      print("Your 2 number is : ", num_2)
      print()
      t.sleep(1)

      answer_computer = num_1 + num_2
      print("Add them and tell the answer")
      print()
      answer_user = int(input("Enter the answer : "))
      print()
      t.sleep(2)

      if answer_computer == answer_user:
        print("Wow! Your answer is correct that is : ", answer_computer)
        print()
        t.sleep(1)
        score = score + 1
        t.sleep(2)
      else:
        print("Opps! Your answer is not correct")
        print()
        t.sleep(1)
        print("Your answer is : ", answer_user, ",But the correct answer is :",
              answer_computer)
        print()
        t.sleep(2)

    print("Here is the result")
    print()
    t.sleep(1)
    print("You have answered : ", score, "correct out of", play_time)
    print()

    # Medium level
  elif choice_level == 2:

    print("You have choosen Medium level")
    print()
    play_time = int(input("Enter number of time you want to play : "))
    print()
    print("Let's Begin")
    print()
    t.sleep(2)
    score = 0

    for i in range(play_time):
      num_1 = r.randint(100, 499)
      num_2 = r.randint(100, 499)
      print("Your 1 number is : ", num_1)
      print()
      print("Your 2 number is : ", num_2)
      print()
      t.sleep(1)
      answer_computer = num_1 + num_2
      print("Add them and tell the answer")
      print()
      answer_user = int(input("Enter the answer : "))
      print()
      t.sleep(2)
      if answer_computer == answer_user:
        print("Wow! Your answer is correct that is : ", answer_computer)
        print()
        t.sleep(1)
        score = score + 1
        t.sleep(2)
      else:
        print("Opps! Your answer is not correct")
        print()
        t.sleep(1)
        print("Your answer is : ", answer_user, ",But the correct answer is ",
              answer_computer)
        print()
        t.sleep(2)

    print("Here is the result")
    print()
    t.sleep(1)
    print("You have answered : ", score, "correct out of", play_time)
    print()

  # Difficult level
  elif choice_level == 3:

    print("You have choosen difficult level")
    print()
    play_time = int(input("Enter number of time you want to play : "))
    print()
    print("Let's Begin")
    print()
    t.sleep(2)
    score = 0

    for i in range(play_time):
      num_1 = r.randint(500, 999)
      num_2 = r.randint(500, 999)
      print("Your 1 number is : ", num_1)
      print()
      print("Your 2 number is : ", num_2)
      print()
      t.sleep(1)
      answer_computer = num_1 + num_2
      print("Add them and tell the answer")
      print()
      answer_user = int(input("Enter the answer : "))
      print()
      t.sleep(2)

      if answer_computer == answer_user:
        print("Wow! Your answer is correct that is : ", answer_computer)
        print()
        t.sleep(1)
        score = score + 1
        t.sleep(2)
      else:
        print("Opps! Your answer is not correct")
        print()
        t.sleep(1)
        print("Your answer is : ", answer_user, ",But the correct answer is :",
              answer_computer)
        print()
        t.sleep(2)

    print("Here is the result")
    print()
    t.sleep(1)
    print("You have answered : ", score, "correct out of", play_time)
    print()

  # Extreme difficult level
  elif choice_level == 4:
    print("You have choosen Extreme difficult level")
    print()
    play_time = int(input("Enter number of time you want to play : "))
    print()
    print("Let's Begin")
    print()
    t.sleep(2)
    score = 0

    for i in range(play_time):
      num_1 = r.randint(1000, 9999)
      num_2 = r.randint(1000, 9999)
      print("Your 1 number is : ", num_1)
      print()
      print("Your 2 number is : ", num_2)
      print()
      t.sleep(1)
      answer_computer = num_1 + num_2
      print("Add them and tell the answer")
      print()
      answer_user = int(input("Enter the answer : "))
      print()
      t.sleep(2)
      if answer_computer == answer_user:
        print("Wow! Your answer is correct that is : ", answer_computer)
        print()
        t.sleep(1)
        score = score + 1
        t.sleep(2)
      else:
        print("Opps! Your answer is not correct")
        print()
        t.sleep(1)
        print("Your answer is : ", answer_user, ",But the correct answer is :",
              answer_computer)
        print()
        t.sleep(2)

    print("Here is the result")
    print()
    t.sleep(1)
    print("You have answered : ", score, "correct out of", play_time)
    print()

  else:
    print("Wrong option selected")
    print()

# Multiplication
elif choice_play == 2:

  print("Welcome to the multiplication game ")
  print()
  print("Please choose the level of the game")
  print()
  print('''
        1 == Easy level
        2 == Medium level
        3 == Difficult level
        4 == Extreme difficult level
        ''')
  print()
  t.sleep(2)
  choice_level = int(input("Enter your choice : "))
  print()

  # Easy level
  if choice_level == 1:

    print("You have choosen Easy level")
    print()
    play_time = int(input("Enter number of time you want to play : "))
    print()
    print("Let's Begin")
    print()
    t.sleep(2)
    score = 0

    for i in range(play_time):
      num_1 = r.randint(1, 15)
      num_2 = r.randint(1, 15)
      print("Your 1 number is : ", num_1)
      print()
      print("Your 2 number is : ", num_2)
      print()
      t.sleep(1)
      answer_computer = num_1 * num_2
      print("Multiply them and tell the answer")
      print()
      answer_user = int(input("Enter the answer : "))
      print()
      t.sleep(2)

      if answer_computer == answer_user:
        print("Wow! Your answer is correct that is : ", answer_computer)
        print()
        t.sleep(1)
        score = score + 1
        t.sleep(2)
      else:
        print("Opps! Your answer is not correct")
        print()
        t.sleep(1)
        print("Your answer is : ", answer_user, ",But the correct answer is :",
              answer_computer)
        print()
        t.sleep(2)

    print("Here is the result")
    print()
    t.sleep(1)
    print("You have answered : ", score, "correct out of", play_time)
    print()

  # Medium level
  elif choice_level == 2:

    print("You have choosen Medium level")
    print()
    play_time = int(input("Enter number of time you want to play : "))
    print()
    print("Let's Begin")
    print()
    t.sleep(2)
    score = 0

    for i in range(play_time):
      num_1 = r.randint(16, 30)
      num_2 = r.randint(16, 30)
      print("Your 1 number is : ", num_1)
      print()
      print("Your 2 number is : ", num_2)
      print()
      t.sleep(1)
      answer_computer = num_1 * num_2
      print("Multiply them and tell the answer")
      print()
      answer_user = int(input("Enter the answer : "))
      print()
      t.sleep(2)

      if answer_computer == answer_user:
        print("Wow! Your answer is correct that is : ", answer_computer)
        print()
        t.sleep(1)
        score = score + 1
        t.sleep(2)
      else:
        print("Opps! Your answer is not correct")
        print()
        t.sleep(1)
        print("Your answer is : ", answer_user, ",But the correct answer is :",
              answer_computer)
        print()
        t.sleep(2)

    print("Here is the result")
    print()
    t.sleep(1)
    print("You have answered : ", score, "correct out of", play_time)
    print()

  # Difficult level
  elif choice_level == 3:

    print("You have choosen Difficult level")
    print()
    play_time = int(input("Enter number of time you want to play : "))
    print()
    print("Let's Begin")
    print()
    t.sleep(2)
    score = 0

    for i in range(play_time):
      num_1 = r.randint(31, 45)
      num_2 = r.randint(31, 45)
      print("Your 1 number is : ", num_1)
      print()
      print("Your 2 number is : ", num_2)
      print()
      t.sleep(1)
      answer_computer = num_1 * num_2
      print("Multiply them and tell the answer")
      print()
      answer_user = int(input("Enter the answer : "))
      print()
      t.sleep(2)
      if answer_computer == answer_user:
        print("Wow! Your answer is correct that is : ", answer_computer)
        print()
        t.sleep(1)
        score = score + 1
        t.sleep(2)
      else:
        print("Opps! Your answer is not correct")
        print()
        t.sleep(1)
        print("Your answer is : ", answer_user, ",But the correct answer is :",
              answer_computer)
        print()
        t.sleep(2)

    print("Here is the result")
    print()
    t.sleep(1)
    print("You have answered : ", score, "correct out of", play_time)
    print()

  # Extreme difficult level
  elif choice_level == 4:

    print("You have choosen Extreme difficult level")
    print()
    play_time = int(input("Enter number of time you want to play : "))
    print()
    print("Let's Begin")
    print()
    t.sleep(2)
    score = 0

    for i in range(play_time):
      num_1 = r.randint(46, 60)
      num_2 = r.randint(46, 60)
      print("Your 1 number is : ", num_1)
      print()
      print("Your 2 number is : ", num_2)
      print()
      t.sleep(1)
      answer_computer = num_1 * num_2
      print("Multiply them and tell the answer")
      print()
      answer_user = int(input("Enter the answer : "))
      print()
      t.sleep(2)

      if answer_computer == answer_user:
        print("Wow! Your answer is correct that is : ", answer_computer)
        print()
        t.sleep(1)
        score = score + 1
        t.sleep(2)

      else:
        print("Opps! Your answer is not correct")
        print()
        t.sleep(1)
        print("Your answer is : ", answer_user, ",But the correct answer is :",
              answer_computer)
        print()
        t.sleep(2)

    print("Here is the result")
    print()
    t.sleep(1)
    print("You have answered : ", score, "correct out of", play_time)
    print()

  else:
    print("Wrong option selected")
    print()

else:
  print("Wrong option selected")
  print()
