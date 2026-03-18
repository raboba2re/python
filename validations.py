def convertion_to_Minutes(days, converstion_units ):
    if converstion_units =="hours":
      return(f"{days} is equal to {days  * 24} {converstion_units}")
    elif converstion_units == "minutes":
        return(f"{days} is equal to {days  * 24 * 60} {converstion_units}")
    else:
        return(f"{converstion_units} is not supported, thank you.")
 
def validation(days_and_unit_dictionary):
    try:
        if days_and_unit_dictionary["days"].isdigit():
            User_number_input = int(days_and_unit_dictionary["days"])
            if User_number_input > 0:
                result =  convertion_to_Minutes(User_number_input, days_and_unit_dictionary["unit"])
                print(result)
            elif User_number_input == 0: 
                print("You entered 'zero', and there can't be zero days, please try again.")   
        else:
            print('Your input is not a number, please try again.')
    except ValueError:
        print("ValueError")