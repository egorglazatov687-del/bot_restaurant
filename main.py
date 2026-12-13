# main.py используется для того, чтобы быть «сердцем» бота: 
# в нём мы создаём экземпляр бота, загружаем токен,
# настраиваем логирование и регистрируем все обработчики из папки handlers. 
# Благодаря этому сам main.py остаётся коротким и читаемым, 
# а вся логика лежит в отдельных модулях.

import asyncio
from vkbottle import Bot
from config import TOKEN
from utils.logger import logger
from handlers import start, echo, сontent, keyboard_menu

async def main():
    """Основная функция запуска бота"""

    # Создаём бота
    bot = Bot(token=TOKEN)

    logger.info("🚀 Запуск бота...")
    logger.info(f"Token: {TOKEN[:20]}...")

    # Регистрируем все обработчики ВАЖНО- СВЕРХУ ВНИЗ
    # await key_menu.register_handlers(bot)
    await keyboard_menu.register_handlers(bot)
    await сontent.register_handlers(bot)
    await start.register_handlers(bot)
    await echo.register_handlers(bot)
    
    # await content.register_handlers(bot)
    # await survey.register_handlers(bot)
    
    
    
    logger.info("✅ Все обработчики зарегистрированы")
    logger.info("🤖 Бот запущен и слушает сообщения...")

    # Запускаем бота
    await bot.run_polling()

if __name__ == "__main__":
    asyncio.run(main())