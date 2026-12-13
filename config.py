import os
from dotenv import load_dotenv


load_dotenv()

TOKEN = os.getenv('MY_TOKEN')
if not TOKEN:
    raise ValueError("токен не найден, в env смотри")