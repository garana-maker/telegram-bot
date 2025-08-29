import requests
import json
from config import currency


class APIException(Exception):
    pass


class GetCurrencies:
    @staticmethod
    def get_price(quote, base, amount):
        if quote == base:
            raise APIException(f'Невозможно обработать одинаковые валюты {quote}')

        try:
            quote_ticker = currency[quote]
        except KeyError:
            raise APIException(f'Валюты "{quote}" нет в списке доступных валют')

        try:
            base_ticker = currency[base]
        except KeyError:
            raise APIException(f'Валюты "{base}" нет в списке доступных валют')

        try:
            amount = float(amount)
        except ValueError:
            raise APIException(f'Не удалось обработать количество "{amount}')

        r = requests.get(f'https://min-api.cryptocompare.com/data/price?fsym={quote_ticker}&tsyms={base_ticker}')
        total_amount = json.loads(r.content)[currency[base]] * float(amount)

        return total_amount
