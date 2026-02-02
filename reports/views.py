from django.db.models import Sum
from rest_framework.views import APIView
from rest_framework.response import Response
from expenses.models import Expense

class CategorySummary(APIView):
    def get(self, request):
        data = (
            Expense.objects
            .values("category")
            .annotate(total=Sum("amount"))
        )
        return Response(data)
