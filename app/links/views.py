from rest_framework.views import APIView
from .serializers import URLSerializer
from rest_framework.response import Response
from django.shortcuts import redirect
from rest_framework import status
from .models import URL
import redis

r = redis.Redis(host='redis', port=6379, decode_responses=True)


class ShortUrlAPIView(APIView):
    def post(self, request):
        serializer = URLSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


class RedirectAPIView(APIView):
    def get(self, request, short_code):
        url_data = r.hgetall(f"url:{short_code}")

        if not url_data:
            try:
                link_obj = URL.objects.get(short_code=short_code)

                r.hset(f"url:{short_code}", mapping={
                    "long_url": link_obj.long_url,
                    "clicks": link_obj.clicks_count
                })
                url_data = {"long_url": link_obj.long_url, "clicks": link_obj.clicks_count}

            except URL.DoesNotExist:
                return Response({'error': "Havola topilmadi"}, status=status.HTTP_404_NOT_FOUND)             
        r.hincrby(f"url:{short_code}", "clicks", 1)

        return redirect(url_data['long_url'])
    

class CountLinkRedirectAPIView(APIView):
    def get(self, request, short_code):
        url_data = r.hgetall(f"url:{short_code}")

        if not url_data:
            try:
                link_obj = URL.objects.get(short_code=short_code)

                r.hset(f"url:{short_code}", mapping={
                    "long_url": link_obj.long_url,
                    "clicks": link_obj.clicks_count
                })
                url_data = {"long_url": link_obj.long_url, "clicks": link_obj.clicks_count}

            except URL.DoesNotExist:
                return Response({'error': "Havola topilmadi"}, status=status.HTTP_404_NOT_FOUND)             
        
        data = {"long_url": url_data['long_url'], 'short_code': short_code, 'clicks': url_data['clicks']}

        return Response(data, status=status.HTTP_200_OK)


        
