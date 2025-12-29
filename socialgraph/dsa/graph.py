from models.user import User

class SocialGraph:
    def __init__(self):
        self.users = {}

    def add_user(self, user_id, username):
        if user_id in self.users:
            raise ValueError("User already exists")
        
        self.users[user_id] =User(user_id, username)