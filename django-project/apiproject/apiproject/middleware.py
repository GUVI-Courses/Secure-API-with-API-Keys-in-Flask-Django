from django.http import JsonResponse
from app.models import APIKey
from django.utils.timezone import now

class APIKeyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/public") or request.path.startswith("/generate-key"):
            return self.get_response(request)

        api_key = request.headers.get("X-API-KEY")
        if not api_key:
            return JsonResponse({"error": "Missing API key"}, status=401)

        try:
            key_obj = APIKey.objects.get(key=api_key, active=True)
        except APIKey.DoesNotExist:
            return JsonResponse({"error": "Invalid API key"}, status=401)

        if key_obj.expiry and key_obj.expiry < now():
            return JsonResponse({"error": "API key expired"}, status=403)

        return self.get_response(request)
