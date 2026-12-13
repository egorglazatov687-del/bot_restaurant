import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from vkbottle.bot import Bot, Message
from vkbottle import EMPTY_KEYBOARD
import text

from keyboards.main_kb import get_menu_now

async def register_handlers(bot: Bot):
    
    @bot.on.message(text="клавиатура")
    async def help_handler(message: Message):
        await message.answer("вот наши команды", keyboard = get_menu_now)
        