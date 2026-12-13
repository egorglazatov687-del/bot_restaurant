import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from vkbottle.bot import Bot, Message
from vkbottle import EMPTY_KEYBOARD
import text


async def register_handlers(bot: Bot):
    """Регистрирует обработчик очистки и эхо-заглушку"""

    @bot.on.message()
    async def main_handler(message: Message):
        print("--- ECHO РАБОТАЕТ ---")
        # Приводим текст к нижнему регистру и убираем пробелы по краям
        text = (message.text or "").lower().strip()

        # Проверяем, не приветствие ли это
        if text in ['текс', 'кскк', 'ррр']:
            await message.answer('gkgh')
            return
        elif text in 'начать':
            await message.answer('запущен')
            return
        # Если это не приветствие — отвечаем «не понял»
        await message.answer(f"я не понял команду, вы написали - {message.text}")