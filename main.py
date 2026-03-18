from validations import validation
User_input = ""
while User_input != "exit":    
    User_input = input(" Please enter  the number of days and covertion units here: \n")
    days_and_unit = User_input.split(":")
    print(days_and_unit) 
    
    #  A dictonary to save the user days and the unit he wants to covert it to.
    days_and_unit_dictionary =  {"days":days_and_unit[0], "unit": days_and_unit[1]}
    print(days_and_unit_dictionary)
    validation()