from django.db import connection
from rest_framework.decorators import api_view
from rest_framework.response import Response
import redis
from django.conf import settings

@api_view(["GET"])
def health(request):
    # DB check
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1;")
        db_ok = True
    except Exception:
        db_ok = False

    redis_ok = False
    try:
        r = redis.from_url(settings.CELERY_BROKER_URL)
        r.ping()
        redis_ok = True
    except Exception:
        redis_ok = False

    status_code = 200 if (db_ok and redis_ok) else 503
    return Response({"db": db_ok, "redis": redis_ok}, status=status_code)
