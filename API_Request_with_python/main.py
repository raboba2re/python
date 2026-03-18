# Practice on how to use the request module
import requests
requests_response = requests.get("https://gitlab.com/api/v4/users/nanuchi/projects")
my_project = requests_response.json()
for project in my_project:
    print(f"Project Name: {project['name']}\n Project Url: {project['web_url']}\n")
