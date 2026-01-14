# accounts/authentication.py
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.tokens import AccessToken
from .models import Account

class AccountJWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth = request.headers.get('Authorization')

        if not auth or not auth.startswith('Bearer '):
            return None

        token = auth.split()[1]

        try:
            decoded = AccessToken(token)
            user_id = decoded['user_id']
            user = Account.objects.get(id=user_id)
        except Exception:
            raise AuthenticationFailed('Invalid token')

        return (user, None)
