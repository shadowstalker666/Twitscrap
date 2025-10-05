from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from bot.tasks import get_usd_rate

class USDRateView(APIView):
    def get(self, request):
        rate = get_usd_rate()
        return Response({"usd_rate": rate})


# Create your views here.
