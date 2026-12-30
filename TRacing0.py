
def get_number_of_racers():
 
 while True : 
   numberof_racers = input("how many players (2 to 4) ? ")
   if numberof_racers.isdecimal() :
      numberof_racers = int(numberof_racers)
      if 2 <= numberof_racers <= 4 :
              return numberof_racers
      else :         
              print("the number of players must be between 2 and 4 .")
              continue
   else :
      print("please type a digit between 2 and 4 .")
      continue

rvalue = get_number_of_racers() # it needs a variable to be stored in 
print(rvalue)
