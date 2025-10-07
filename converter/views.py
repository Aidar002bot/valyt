# converter/views.py
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def convert_currency(request):
    # Получаем параметры запроса с дефолтными значениями
    amount = float(request.GET.get('amount', 1))   # по умолчанию 1
    from_currency = request.GET.get('from', 'USD') # по умолчанию USD
    to_currency = request.GET.get('to', 'KGS')     # по умолчанию KGS

    # Запрос к внешнему API
    url = f"https://api.exchangerate.host/convert?from={from_currency}&to={to_currency}&amount={amount}"
    response = requests.get(url).json()

    # Получаем курс из info.rate для надёжности
    rate = response.get('info', {}).get('rate')
    if rate:
        result = amount * rate
    else:
        result = None

    return Response({
        "from": from_currency,
        "to": to_currency,
        "amount": amount,
        "rate": rate,
        "result": result
    })
