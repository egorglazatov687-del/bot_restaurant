from vkbottle import Keyboard, KeyboardButtonColor, Text


# PRIMARY - синий
# SECONDARY - серый 
# POSITIVE - зеленый
# NEGATIVE - красный

def get_menu_now():
    keyboard = Keyboard(one_time=False, inline=False)

    keyboard.add(
        Text('начать'),
        color = KeyboardButtonColor.POSITIVE 
    )

    keyboard.add(
        Text('помощь'),
        color = KeyboardButtonColor.NEGATIVE 
    )

    keyboard.row()

    keyboard.add(
        Text('правила'),
        color = KeyboardButtonColor.POSITIVE 
    )

    keyboard.add(
        Text('меню'),
        color = KeyboardButtonColor.POSITIVE 
    )
    return keyboard.get_json()