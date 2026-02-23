from django.db import models


class URL(models.Model):
    long_url = models.URLField(max_length=2000)
    short_code = models.CharField(max_length=15, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    clicks_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.short_code} -> {self.long_url[:30]}..."