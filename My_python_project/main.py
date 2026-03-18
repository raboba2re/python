from user import User
from post import Post
user = User("John Doe", "john.doe@example.com", "password123", "Software Engineer")
user.print_user_info()
user.change_job_title("Senior Software Engineer")
user.print_user_info()

first_post = Post(f"My first Post", "This is the content of my first post", user.name)
first_post.print_post_info()