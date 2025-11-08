from django.shortcuts import render
from .models import APIKey
import uuid
from datetime import timedelta
from django.utils.timezone import now
from django.http import JsonResponse
# Create your views here.
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def generate_key(request, username):
    key = str(uuid.uuid4())
    expiry = now() + timedelta(days=30)
    new_key = APIKey.objects.create(user=username, key=key, expiry=expiry)
    return JsonResponse({"api_key": key, "user": username, "expiry": expiry.isoformat()})




def public(request):
    return JsonResponse({"message": "This is a public endpoint."})

def secure_data(request):
    return JsonResponse({"message": "You accessed secure data with a valid API key."})