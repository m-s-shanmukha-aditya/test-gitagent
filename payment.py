from auth import authenticate
from database import save_payment


def process_payment():
    authenticate()
    save_payment()