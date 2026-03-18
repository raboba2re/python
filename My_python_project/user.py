# creating the user class 
class User:
    def __init__(self, name, user_email, password, current_Job_title):
        
        self.name = name
        self.user_email = user_email
        self.password = password
        self.current_job = current_Job_title
        
    def change_password(self, new_passoword):
        self.password = new_passoword
        
    def change_job_title(self, new_job_title):
        self.current_job = new_job_title
         
    def print_user_info(self):
        print(f"The User, {self.name} works as a {self.current_job} and you can reach them at {self.user_email}.")


