import sys
from pathlib import Path
# Добавляем родительскую директорию в путь поиска модулей
sys.path.append(str(Path(__file__).parent.parent))
from vkbottle.bot import Bot, Message
from text import hello, bot_list, commands, menu, help, guide


BAD_WORDS = {'спам', 'реклама', 'оскорбления'}

def bad_words(message: Message) -> bool:
    text = (message.text or "").lower()
    return any(word in text for word in BAD_WORDS)


async def register_handlers(bot: Bot):
    """Регистрирует обработчики команд"""

    # @bot.on.message(text="начать")
    # async def hello_handler(message: Message):
    #     await message.answer("gпровека кнопки начать")

    @bot.on.message(func=bad_words)
    async def hello_handler(message: Message):
        await message.answer("пожалуйста не используй плохие слова")

    @bot.on.message(text="мой ID")
    async def id_handler(message: Message):
        
        user_id = message.from_id
        users = await message.ctx_api.users.get(
        user_ids=user_id)
        first_name = users[0].first_name
        await message.answer(f"Привет, {first_name}! Вот твой айди - {user_id}")

        # logger.info(f"Пользователь {message.from_id} запросил свой ID")
        # await message.answer(bot_text.ID_MESSAGE.format(user_id=message.from_id))
        
    @bot.on.message(text=hello)
    async def hello_handler(message: Message):
        await message.answer(bot_list)
    
    
    @bot.on.message(text='list')
    async def list_handler(message: Message):
        await message.answer(commands)
    
    
    @bot.on.message(text='menu')
    async def menu_handler(message: Message):
        await message.answer(menu)
    
    
    @bot.on.message(text='help')
    async def help_handler(message: Message):
        await message.answer(help)           
   
    
    @bot.on.message(text='guide')
    async def guide_handler(message: Message):
        await message.answer(guide)           
    