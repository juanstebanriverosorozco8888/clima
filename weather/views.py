from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.conf import settings
import requests
from datetime import datetime, timezone
from .models import FavoriteCity, ClimateQuery
from .serializers import FavoriteCitySerializer, ClimateQuerySerializer, ClimateQueryCreateSerializer


class FavoriteCityViewSet(viewsets.ModelViewSet):
    serializer_class = FavoriteCitySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FavoriteCity.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ClimateQueryViewSet(viewsets.ModelViewSet):
    """ViewSet para consultar clima de ciudades en Colombia"""
    serializer_class = ClimateQuerySerializer
    permission_classes = [AllowAny]  # Sin necesidad de autenticación
    http_method_names = ['get', 'post']  # Solo GET y POST

    def get_queryset(self):
        return ClimateQuery.objects.all().order_by('-created_at')

    def get_serializer_class(self):
        """Usar diferentes serializers para POST y GET"""
        if self.action == 'create':
            return ClimateQueryCreateSerializer
        return ClimateQuerySerializer

    def create(self, request, *args, **kwargs):
        """
        POST /api/weather/climate/
        Body: {"city_name": "Bogota"}
        Consulta la API externa y guarda los datos en la BD
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        city_name = serializer.validated_data.get('city_name')

        try:
            # Consultar API de OpenWeatherMap
            weather_data = self._fetch_weather_from_api(city_name)

            # Crear registro en la base de datos
            climate_query = ClimateQuery.objects.create(
                city_name=weather_data['city_name'],
                country=weather_data['country'],
                latitude=weather_data['latitude'],
                longitude=weather_data['longitude'],
                temperature=weather_data['temperature'],
                feels_like=weather_data['feels_like'],
                description=weather_data['description'],
                humidity=weather_data['humidity'],
                wind_speed=weather_data['wind_speed'],
                pressure=weather_data['pressure'],
                cloudiness=weather_data['cloudiness'],
                rain=weather_data.get('rain'),
                snow=weather_data.get('snow'),
                sunrise=weather_data['sunrise'],
                sunset=weather_data['sunset'],
            )

            # Retornar con ClimateQuerySerializer (todos los datos)
            response_serializer = ClimateQuerySerializer(climate_query)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)

        except requests.exceptions.RequestException as e:
            return Response(
                {'error': f'Error consultando la API: {str(e)}'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        except Exception as e:
            return Response(
                {'error': f'Error procesando datos: {str(e)}'},
                status=status.HTTP_400_BAD_REQUEST
            )

    def _fetch_weather_from_api(self, city_name):
        """
        Obtener datos de clima desde OpenWeatherMap API.
        Solo busca ciudades en Colombia.
        """
        api_key = settings.OPENWEATHER_API_KEY

        # Búsqueda limitada a Colombia
        location = f"{city_name},Colombia"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={location}&units=metric&lang=es&appid={api_key}"

        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        if response.status_code != 200:
            raise Exception(f"Error de API OpenWeatherMap: {data.get('message', 'Error desconocido')}")

        # Convertir timestamps UNIX a datetime
        sunrise = datetime.fromtimestamp(data['sys']['sunrise'], tz=timezone.utc)
        sunset = datetime.fromtimestamp(data['sys']['sunset'], tz=timezone.utc)

        return {
            'city_name': data['name'],
            'country': data['sys']['country'],
            'latitude': data['coord']['lat'],
            'longitude': data['coord']['lon'],
            'temperature': data['main']['temp'],
            'feels_like': data['main']['feels_like'],
            'description': data['weather'][0]['description'],
            'humidity': data['main']['humidity'],
            'wind_speed': data['wind']['speed'],
            'pressure': data['main']['pressure'],
            'cloudiness': data['clouds']['all'],
            'rain': data.get('rain', {}).get('1h'),
            'snow': data.get('snow', {}).get('1h'),
            'sunrise': sunrise,
            'sunset': sunset,
        }
