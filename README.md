# Clima App - API Weather con Django REST Framework

Aplicación web para gestionar consultas de clima, ciudades favoritas, historial y autenticación JWT.

## Características

✅ **Registrar usuarios** - Endpoint para crear nuevas cuentas  
✅ **Guardar ciudades favoritas** - CRUD de ciudades favoritas  
✅ **Consultar clima actual** - Integración con OpenWeatherMap API  
✅ **Historial de consultas** - Almacenamiento en MySQL  
✅ **Autenticación JWT** - Protección de rutas con tokens JWT  

## Requisitos Previos

- Python 3.9+
- MySQL Server instalado y corriendo
- pip (gestor de paquetes Python)

## Instalación y Configuración

### 1. Clonar o descargar el proyecto

```bash
cd c:\Users\SENA\Documents\Clima
```

### 2. Crear base de datos MySQL

**Opción A: Usar línea de comandos MySQL**

```sql
mysql -u root -p
```

Dentro de MySQL, ejecuta:

```sql
CREATE DATABASE clima_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

**Opción B: Usar DBEaver**

1. Abre DBEaver
2. Click derecho en "Databases" → "Create New Database"
3. Nombre: `clima_db`
4. Click "Finish"

### 3. Configurar variables de entorno

El proyecto utiliza un archivo `.env` para gestionar las credenciales y configuración sensible.

**Paso 1:** Copia el archivo de ejemplo y actualiza tus credenciales:

```bash
copy .env.example .env
```

**Paso 2:** Abre el archivo `.env` y configura tus variables:

```env
# Database MySQL
DB_ENGINE=django.db.backends.mysql
DB_NAME=clima_db
DB_USER=root
DB_PASSWORD=tu_contraseña_mysql    # Tu contraseña MySQL
DB_HOST=localhost
DB_PORT=3306

# OpenWeatherMap API
OPENWEATHER_API_KEY=tu_api_key      # Tu API key de OpenWeatherMap

# Django (opcional)
SECRET_KEY=tu_clave_secreta_django
DEBUG=True
JWT_SECRET_KEY=tu_clave_jwt
```

**⚠️ Importante:** El archivo `.env` contiene credenciales y NO debe ser compartido. Está incluido en `.gitignore`.

### 4. Obtener API Key de OpenWeatherMap

1. Ve a https://openweathermap.org/api
2. Regístrate y obtén tu API key gratuita
3. Actualiza en el archivo `.env`:

```env
OPENWEATHER_API_KEY=tu_api_key_aqui
```

### 5. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar migraciones

```bash
python manage.py migrate
```

### 7. Crear superusuario (opcional, para admin)

```bash
python manage.py createsuperuser
```

### 8. Iniciar servidor de desarrollo

```bash
python manage.py runserver
```

El servidor estará disponible en: `http://127.0.0.1:8000/`

---

## Endpoints API

### Autenticación

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/token/` | Obtener access token y refresh token |
| POST | `/api/token/refresh/` | Refrescar access token |

**Ejemplo - Obtener Token:**

```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "usuario", "password": "contraseña123"}'
```

Respuesta:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Usuarios

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| POST | `/api/users/register/` | Registrar nuevo usuario | ❌ |
| GET | `/api/users/me/` | Obtener perfil actual | ✅ |
| PUT | `/api/users/profile_update/` | Actualizar perfil | ✅ |

**Ejemplo - Registrar Usuario:**

```bash
curl -X POST http://localhost:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "juan",
    "email": "juan@example.com",
    "password": "MiPassword123",
    "password_confirm": "MiPassword123",
    "first_name": "Juan",
    "last_name": "Pérez"
  }'
```

**Ejemplo - Obtener Perfil:**

```bash
curl -X GET http://localhost:8000/api/users/me/ \
  -H "Authorization: Bearer TOKEN_AQUI"
```

### Ciudades Favoritas

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| GET | `/api/weather/favorites/` | Listar favoritos | ✅ |
| POST | `/api/weather/favorites/` | Agregar favorito | ✅ |
| DELETE | `/api/weather/favorites/{id}/` | Eliminar favorito | ✅ |

**Ejemplo - Agregar Favorito:**

```bash
curl -X POST http://localhost:8000/api/weather/favorites/ \
  -H "Authorization: Bearer TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{
    "city_name": "Bogotá",
    "country": "CO",
    "latitude": 4.7110,
    "longitude": -74.0721
  }'
```

### Clima

| Método | Endpoint | Descripción | Auth |
|--------|----------|-------------|------|
| POST | `/api/weather/current/fetch_weather/` | Consultar clima actual | ✅ |
| GET | `/api/weather/current/history/` | Obtener historial | ✅ |

**Ejemplo - Consultar Clima:**

```bash
curl -X POST http://localhost:8000/api/weather/current/fetch_weather/ \
  -H "Authorization: Bearer TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{"city": "Bogotá"}'
```

**Ejemplo - Historial con Filtros:**

```bash
curl -X GET "http://localhost:8000/api/weather/current/history/?city=Bogotá&limit=10" \
  -H "Authorization: Bearer TOKEN_AQUI"
```

---

## Admin Django

Accede a: `http://localhost:8000/admin/`

- Usuario: superuser creado
- Gestiona usuarios, favoritos, historial de consultas, etc.

---

## Estructura del Proyecto

```
Clima/
├── manage.py
├── requirements.txt
├── README.md
├── clima_project/
│   ├── __init__.py
│   ├── settings.py       # Configuración Django (BD, JWT, APPS)
│   ├── urls.py          # URLs principales
│   ├── wsgi.py
│   └── asgi.py
├── users/               # App: Usuarios y perfiles
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
└── weather/            # App: Clima y favoritos
    ├── migrations/
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    └── apps.py
```

---

## Modelos de Base de Datos

### users_profile
- `id` - PK
- `user_id` - FK a User
- `phone` - Teléfono (opcional)
- `country` - País (opcional)
- `city` - Ciudad (opcional)
- `created_at` - Fecha creación
- `updated_at` - Fecha actualización

### weather_favoritecity
- `id` - PK
- `user_id` - FK a User
- `city_name` - Nombre ciudad
- `country` - País
- `latitude` - Latitud
- `longitude` - Longitud
- `created_at` - Fecha creación

### weather_weatherquery
- `id` - PK
- `user_id` - FK a User
- `city_name` - Nombre ciudad
- `country` - País
- `temperature` - Temperatura actual (°C)
- `humidity` - Humedad (%)
- `wind_speed` - Velocidad viento (m/s)
- `description` - Descripción del clima
- `sunrise / sunset` - Hora salida/puesta sol
- `query_date` - Fecha de consulta

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'mysqlclient'"
```bash
pip install mysqlclient
# En Windows, puede requerir: pip install mysqlclient --only-binary :all:
```

### "Access denied for user 'root'@'localhost'"
Verifica credenciales en `settings.py` y que MySQL esté corriendo.

### "Table doesn't exist"
```bash
python manage.py makemigrations
python manage.py migrate
```

### Error con OpenWeatherMap API
- Verifica que tu API key sea válida
- Comprueba que el servidor de OpenWeatherMap esté disponible
- Usa `requests` para debuggear

---

## Próximos Pasos (Opcional)

1. **Email verificación** - Añadir validación por email
2. **Rate limiting** - Limitar consultas por usuario
3. **Cache** - Cachear resultados de clima
4. **Frontend** - Crear interfaz React/Vue
5. **Deploy** - Desplegar a Heroku/AWS/DigitalOcean

---

## Soporte

Para preguntas o issues, revisa la documentación de:
- Django: https://docs.djangoproject.com/
- DRF: https://www.django-rest-framework.org/
- JWT: https://django-rest-framework-simplejwt.readthedocs.io/
