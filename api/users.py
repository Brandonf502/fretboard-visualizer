from fastapi import APIRouter

router = APIRouter()

class User:
    def __init__(self):
        pass

class Guest(User):
    pass

class AuthenticatedUser(User):
    def __init__(self, id, username, email, password):
        super().__init__()
        self.id = id
        self.username = username
        self.email = email
        self.password = password


