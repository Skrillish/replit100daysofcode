
birthYear = int(input("What year were you born? "))
if birthYear <= 1861:
  print("You are a Missionary Generation.")
elif birthYear >= 1841 and birthYear <= 1860:
  print("Hey, Progressive Generation! Colonial mfs!")
elif birthYear >= 1997 and birthYear <= 2012:
  print("Gen Z! What's popping?")
elif birthYear >= 2013 and birthYear <= 2025:
  print("Generation Alpha! The age of AI!")
else: 
  print("You're not welcome here!")

