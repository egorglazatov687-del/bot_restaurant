from vkbottle import Keyboard, KeyboardButtonColor, Text


# PRIMARY - синий
# SECONDARY - серый 
# POSITIVE - зеленый
# NEGATIVE - красный

def get_menu_now():
    keyboard = Keyboard(one_time=False, inline=False)

    keyboard.add(
        Text('начать',
        payload={"action": "start"}),
        color = KeyboardButtonColor.POSITIVE
    )

    keyboard.add(
        Text('помощь',
        payload={"action": "help"}),
        color = KeyboardButtonColor.NEGATIVE 
    )

    keyboard.row()

# второй ряд
    keyboard.add(
        Text('команды',
        payload={"action": "commands"}),
        color = KeyboardButtonColor.POSITIVE 
    )

    keyboard.add(
        Text('меню',
        payload={"action": "menu"}),
        color = KeyboardButtonColor.POSITIVE 
    )
    return keyboard.get_json()