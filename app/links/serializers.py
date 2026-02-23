from rest_framework.serializers import ModelSerializer, Serializer
from .models import URL
from .encode import create_short_url

class URLSerializer(ModelSerializer):
    class Meta:
        model = URL
        fields = ('long_url', 'short_code', 'created_at', 'clicks_count')
        read_only_fields = ('short_code', 'created_at', 'clicks_count')

    def create(self, validated_data):
        long_url = validated_data.get('long_url')
        short_code = create_short_url(long_url=long_url)
        validated_data['short_code'] = short_code

        return super().create(validated_data)
