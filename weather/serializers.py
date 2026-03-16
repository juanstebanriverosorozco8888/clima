from rest_framework import serializers
from .models import FavoriteCity, ClimateQuery


class FavoriteCitySerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteCity
        fields = ['id', 'city_name', 'country', 'latitude', 'longitude', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ClimateQueryCreateSerializer(serializers.Serializer):
    """Serializer para crear una consulta de clima - solo acepta city_name"""
    city_name = serializers.CharField(max_length=100)


class ClimateQuerySerializer(serializers.ModelSerializer):
    class Meta:
        model = ClimateQuery
        fields = ['id', 'city_name', 'country', 'temperature', 'feels_like', 'description',
                  'humidity', 'wind_speed', 'pressure', 'cloudiness', 'latitude', 'longitude',
                  'rain', 'snow', 'sunrise', 'sunset', 'created_at']
        read_only_fields = ['id', 'created_at']

