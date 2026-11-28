from django.shortcuts import render
from django.views.generic import View
import json
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

# Create your views here.

@method_decorator(csrf_exempt, name='dispatch')
class DicountView(View):
    def post(self, request):
        data = json.loads(request.body)
        price = data.get("price")
        discount_percentage = data.get("discount_percentage")
        discount_amount = (price * discount_percentage) / 100
        final_price = price - discount_amount
        result = {
            "price" : price,
            "discount_percentage" : discount_percentage,
            "discount_amount" : discount_amount,
            "final_price" : final_price
        }
        return JsonResponse(result)