import telebot
from config import TOKEN, currency
from extentions import GetCurrencies, APIException

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start', 'help'])
def start(message):
    text ='''Чтобы начать работу введите команду в следующем формате:
<имя валюты> <в какую валюту перевести> <количество>
Посмотреть доступные валюты: /values'''
    bot.reply_to(message, text)


@bot.message_handler(commands=['values'])
def show_currency(message):
    text = "Список доступных валют:"
    for val in currency.keys():
        text = '\n- '.join((text, val))
    bot.reply_to(message, text)


@bot.message_handler(content_types=['text'])
def covert(message):
    try:
        values = message.text.lower().split(' ')

        if len(values) != 3:
            raise APIException('Неверное количество параметров.')

        quote, base, amount = values
        total_amount = GetCurrencies.get_price(quote, base, amount)

    except APIException as e:
        bot.reply_to(message, f'Ошибка пользователя:\n{e}')

    except Exception as e:
        bot.reply_to(message, f'Не удалось обработать команду:\n{e}')

    else:
        text = f'Цена {amount} {quote} в {base}: {round(total_amount, 3)}'
        bot.send_message(message.chat.id, text)

bot.polling()
