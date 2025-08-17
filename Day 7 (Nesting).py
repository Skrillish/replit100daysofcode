
tvShow = input("What's your favorite TV show? ")
if tvShow == "Prison Break":
  print("Good! That's my favorite, too")
  faveCharacter = input("Who's your favorite character? ")
  if faveCharacter == "Michael":
    print("Right 👍")
    print()
  else:
    print("No way!")
elif tvShow == "The Chase":
  print("Yeah, that's a good show, too")
else:
  print("I don't know that one")
  print()
  print("👮 Fake Fan Finder 👀")
  print("---------------------")
animeShow = input("What's your favorite anime show? ")
if animeShow == "Naruto":
  print("Oh really?!")
  faveCharacter = input("Name me any of the character? ")
  if faveCharacter == "Uzumaki Naruto":
    print("Hmmm, I'm not convinced. You got that by pure chance")
    faveFood = input("What is his favorite food? ")
    if faveFood == "noodles":
      print("Hmph! Not truly satisfied with your answer because there is a particular name for the food, but you didn't mention it. I will ask you one last question to confirm your fandom tho")
      faveGuardian = input("What's the name of the guardan meant to keep Naruto's Nine-Tails chakra under control with his Wood Releae suppresion jutsu? ")
      if faveGuardian == "Umm...":
        print("See! FAKE!")
      else:
        print("I knew it! You're a true fan!")
      
elif animeShow == "One Piece":
  print("Yeah, that's a good show, too")
else:
  print("I don't know that one")
  print()
  print()
  print ("Are you a superfan of 'The Big Bang Theory' or a fake fan? ")
  print()
  print("Answer these questions to find out.")

  Glasses = input("Does someone wear glasses? ")
  if Glasses == "yes":
    print("Correct!")
  else:
    print("Wrong!")
    WhoGlasses = input("And who wears glasses? ")
    if WhoGlasses == "Leonard":
      print("You got it")
    else:
      print("Try again!")
