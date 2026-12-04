# Импорт load_dotenv.
from dotenv import load_dotenv 

# Импорт библиотеки для работы с окружением.
import os

# Загрузка переменных из .env
load_dotenv(dotenv_path='.env')

# Теперь переменные доступны через os.environ
secret_key = os.getenv('SECRET_KEY')

def print_author():
    author = os.getenv('AUTHOR')
    print(f"Автор проекта: {author}")

print_author()

print(secret_key) # Выведет: 12345
