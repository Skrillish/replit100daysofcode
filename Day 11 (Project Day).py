

# days_this_year = int(input("How many days are in this year?"))

# days_in_year = 365
# days_in_leapyear = 366
# hours_in_day = 24
# minutes_in_hour = 60
# seconds_in_minute = 60


# result = days_in_year * hours_in_day * minutes_in_hour * seconds_in_minute

# leapyear_result = days_in_leapyear * hours_in_day * minutes_in_hour * seconds_in_minute


# if days_this_year == 366:
#   print("Number of seconds in a leap year are", leapyear_result)
# else:
#   print("Number of seconds in a year are", result)
  
  

days_in_a_year = int(input("How many days in a year?"))
  
days_per_year = 365
days_per_leapyear = 366
hours_per_day = 24
minutes_per_hour = 60
seconds_per_minute = 60
seconds_per_day = 86400
  
outcome = days_per_year * seconds_per_day
  
leapyear_outcome = days_per_leapyear * seconds_per_day
  
  
if days_in_a_year == 366:
  print("The number of seconds in a leap year are", leapyear_outcome)
else:
  print("The number of seconds in a year are", outcome)
  

  