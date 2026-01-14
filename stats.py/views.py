
from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.models import Account

class UserStatsView(APIView):
    def get(self, request):
        users = Account.objects.all()
        return Response({
            'total_users': users.count(),
            'users': [
                {'username': u.username, 'task_count': u.tasks.count()}
                for u in users
            ]
        })
