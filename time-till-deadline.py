from datetime import datetime 
user_input = input ("enter your goal with a dealine separeted by colon (:). \n")
input_list = user_input.split(":")
goal = input_list[0]
deadline = input_list[1]

deadline_date = datetime.strptime(deadline,"%d.%m.%Y")
# calculate how many days from now the users has till the dealine
todays_date= datetime.today()
time_left = deadline_date -todays_date
print (f"Dear user the time remaing for your {goal} is {time_left.days} days")