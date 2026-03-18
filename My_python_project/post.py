class   Post:
    def __init__(self, title, content, author):
        self.title = title
        self.content = content
        self.author = author

    def print_post_info(self):
        print(f"Title: {self.title}\nContent: {self.content}\nAuthor: {self.author}")