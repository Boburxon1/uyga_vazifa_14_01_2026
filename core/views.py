from rest_framework.views import APIView
from rest_framework.response import Response

class ApiRootView(APIView):
    def get(self, request):
        return Response({
            "message": "ToDo Task Manager API",
            "available_endpoints": {
                "swagger": "/api/schema/swagger-ui/",
                "register": "/auth/register/",
                "login": "/auth/login/",
                "logout": "/auth/logout/",
                "me": "/auth/me/",
                "tasks": "/tasks/",
                "stats": "/stats/users/"
            }
        })
