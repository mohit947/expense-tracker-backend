import requests
from rest_framework.views import APIView
from rest_framework.response import Response

class ConvertCurrency(APIView):
    def get(self, request):
        amount = request.GET.get("amount")
        from_currency = request.GET.get("from", "USD")
        to_currency = request.GET.get("to", "INR")

        url = "https://api.frankfurter.app/latest"
        params = {
            "amount": amount,
            "from": from_currency,
            "to": to_currency,
        }

        res = requests.get(url, params=params)
        return Response(res.json())
