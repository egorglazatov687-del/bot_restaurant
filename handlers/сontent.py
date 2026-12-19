import sys
from pathlib import Path
# Добавляем родительскую директорию в путь поиска модулей
sys.path.append(str(Path(__file__).parent.parent))
from vkbottle.bot import Bot, Message
import text as text



async def register_handlers(bot: Bot):
    
    
    
    @bot.on.message(text=["пицца", "Пицца", "ПИЦЦА"])
    async def hello_handler(message: Message):
        await message.answer("уже готовится")