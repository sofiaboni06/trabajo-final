from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken

# En este módulo se definen las vistas para autenticación con JWT
# Proporciona endpoints para obtener tokens y realizar login

class LoginView(APIView):
    """
    Esta vista se encarga de autenticar a un usuario y retornar un token JWT.
    El token se puede utilizar para acceder a endpoints protegidos.
    """

    def post(self, request):
        """
        Este método maneja las solicitudes POST para login.
        Valida las credenciales del usuario y retorna access y refresh tokens.
        """
        # Se obtienen las credenciales del cuerpo de la solicitud
        username = request.data.get('username')
        password = request.data.get('password')

        # Se verifica que se hayan proporcionado ambas credenciales
        if not username or not password:
            # Si faltan credenciales, retorna un error 400
            return Response(
                {'error': 'username y password son requeridos'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Se intenta obtener el usuario con las credenciales proporcionadas
        try:
            # Se busca el usuario en la base de datos de Django
            user = User.objects.get(username=username)
            # Se verifica que la contraseña sea correcta
            if not user.check_password(password):
                # Si la contraseña es incorrecta, retorna un error 401
                return Response(
                    {'error': 'Credenciales inválidas'},
                    status=status.HTTP_401_UNAUTHORIZED
                )
        except User.DoesNotExist:
            # Si el usuario no existe, retorna un error 401
            return Response(
                {'error': 'Credenciales inválidas'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # Se generan los tokens JWT para el usuario
        refresh = RefreshToken.for_user(user)
        access = refresh.access_token

        # Se retorna una respuesta exitosa con los tokens
        return Response({
            'usuario': user.username,
            'access': str(access),
            'refresh': str(refresh)
        }, status=status.HTTP_200_OK)


class RefreshTokenView(APIView):
    """
    Esta vista se encarga de refrescar el access token utilizando el refresh token.
    Permite obtener un nuevo access token sin necesidad de proporcionar credenciales nuevamente.
    """

    def post(self, request):
        """
        Este método maneja las solicitudes POST para refrescar el token.
        Valida el refresh token y retorna un nuevo access token.
        """
        # Se obtiene el refresh token del cuerpo de la solicitud
        refresh_token = request.data.get('refresh')

        # Se verifica que se haya proporcionado un refresh token
        if not refresh_token:
            # Si no se proporciona, retorna un error 400
            return Response(
                {'error': 'refresh token es requerido'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Se valida el refresh token
            refresh = RefreshToken(refresh_token)
            # Se genera un nuevo access token
            access = refresh.access_token

            # Se retorna el nuevo access token
            return Response({
                'access': str(access)
            }, status=status.HTTP_200_OK)
        except Exception as e:
            # Si hay error al validar el token, retorna un error 401
            return Response(
                {'error': 'Refresh token inválido o expirado'},
                status=status.HTTP_401_UNAUTHORIZED
            )
