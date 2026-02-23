from django.core.management.base import BaseCommand
from django.core.cache import cache
import redis
from links.models import URL  
import time

r = redis.Redis(host='redis', port=6379, decode_responses=True)

class Command(BaseCommand):
    help = "Redisdagi clicklarni PostgreSQL bazasiga sinxronizatsiya qiladi"

    def handle(self, *args, **options):
        self.stdout.write("Sinxronizatsiya boshlandi...")

        while True:
            try:
                keys = r.keys("url:*")
                updated_count = 0

                for key in keys:
                    parts = key.split(':')
                    if len(parts) != 2:
                        continue
                    short_code = parts[1]
                    redis_clicks = r.hget(key, "clicks")
        
                    if redis_clicks:
                        URL.objects.filter(short_code=short_code).update(clicks_count=int(redis_clicks))
                        updated_count += 1

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Xatolik yuz berdi: {e}"))
        
            self.stdout.write(self.style.SUCCESS(f"Muvaffaqiyatli yakunlandi: {updated_count} ta havola yangilandi."))
            self.stdout.write(self.style.SUCCESS(f"5 daqiqa kutilmoda..."))
            time.sleep(60)
