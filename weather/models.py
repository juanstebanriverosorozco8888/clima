from django.db import models
from django.contrib.auth.models import User


class FavoriteCity(models.Model):
    """Model to store user's favorite cities"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorite_cities')
    city_name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['user', 'city_name', 'country']
        verbose_name = "Favorite City"
        verbose_name_plural = "Favorite Cities"

    def __str__(self):
        return f"{self.city_name}, {self.country} ({self.user.username})"


class ClimateQuery(models.Model):
    """Model to store climate queries from OpenWeatherMap API"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='climate_queries', null=True, blank=True)
    city_name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    temperature = models.FloatField()
    feels_like = models.FloatField()
    description = models.CharField(max_length=255)
    humidity = models.IntegerField()
    wind_speed = models.FloatField()
    pressure = models.IntegerField()
    cloudiness = models.IntegerField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    rain = models.FloatField(null=True, blank=True)
    snow = models.FloatField(null=True, blank=True)
    sunrise = models.DateTimeField()
    sunset = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Climate Query"
        verbose_name_plural = "Climate Queries"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.city_name}, {self.country} - {self.created_at}"




