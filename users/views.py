from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import TokenError
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from .models import Profile
from .serializers import UserSerializer, UserRegistrationSerializer, ProfileSerializer, TokenLoginSerializer


class LoginWithTokenView(APIView):
    """
    Vista que genera un formulario HTML automático para validar tokens JWT.
    DRF renderiza el formulario sin necesidad de templates.
    - GET: Muestra el formulario (generado automáticamente por DRF)
    - POST: Valida el token JWT y crea sesión en Django
    """
    permission_classes = [AllowAny]

    def get(self, request):
        """GET: Muestra el estado de autenticación"""
        if request.user.is_authenticated:
            user_serializer = UserSerializer(request.user)
            return Response({
                'message': '✅ Ya estás logueado',
                'authenticated': True,
                'user': user_serializer.data
            }, status=status.HTTP_200_OK)
        
        # Devolver el formulario vacío si no está autenticado
        serializer = TokenLoginSerializer()
        return Response(serializer.data)

    def post(self, request):
        """POST: Valida el token JWT y crea una sesión en Django"""
        serializer = TokenLoginSerializer(data=request.data)
        
        if serializer.is_valid():
            token = serializer.validated_data.get('token')
            
            try:
                # Validar el token JWT
                jwt_auth = JWTAuthentication()
                validated_token = jwt_auth.get_validated_token(token)
                user = jwt_auth.get_user(validated_token)
                
                if user is None:
                    return Response(
                        {'error': '❌ Usuario no encontrado en la base de datos'},
                        status=status.HTTP_401_UNAUTHORIZED
                    )
                
                # Crear sesión de Django para el usuario
                # Esto guarda la sesión en la BD y en cookies del navegador
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')
                
                # Asegurar que la sesión se guarde
                request.session.modified = True
                
                # Devolver información del usuario
                user_serializer = UserSerializer(user)
                
                return Response({
                    'message': '✅ Login exitoso - Sesión persistent',
                    'authenticated': True,
                    'username': user.username,
                    'user_id': user.id,
                    'user': user_serializer.data
                }, status=status.HTTP_200_OK)
                
            except TokenError as e:
                return Response(
                    {'error': f'❌ Token inválido o expirado: {str(e)}'},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            except User.DoesNotExist:
                return Response(
                    {'error': '❌ Usuario del token no existe en la base de datos'},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            except Exception as e:
                return Response(
                    {'error': f'❌ Error en autenticación: {str(e)}'},
                    status=status.HTTP_401_UNAUTHORIZED
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def login_with_token(request):
    """Referencia a la clase APIView para URLs"""
    view = LoginWithTokenView.as_view()
    return view(request)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user_info(request):
    """Obtiene la información del usuario actual - Requiere autenticación"""
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


class LogoutView(APIView):
    """
    Cierra la sesión del usuario actual.
    - Requiere autenticación
    - Elimina la sesión de Django
    - Limpia las cookies
    """
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        username = request.user.username
        logout(request)
        return Response({
            'message': f'✅ Sesión de {username} cerrada exitosamente',
            'authenticated': False
        }, status=status.HTTP_200_OK)


def logout_user(request):
    """Referencia a la clase APIView para URLs"""
    view = LogoutView.as_view()
    return view(request)


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_permissions(self):
        if self.action == 'create' or self.action == 'register':
            return [AllowAny()]
        return [IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Usuario registrado exitosamente'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], permission_classes=[AllowAny()])
    def register(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Usuario registrado exitosamente'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated()])
    def me(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

    @action(detail=False, methods=['put'], permission_classes=[IsAuthenticated()])
    def profile_update(self, request):
        try:
            profile = request.user.profile
        except Profile.DoesNotExist:
            profile = Profile.objects.create(user=request.user)
        
        serializer = ProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
