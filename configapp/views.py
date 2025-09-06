from rest_framework import viewsets, permissions
from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            # admin hamma ishlarni ko‘radi
            return Task.objects.all()
        else:
            # user faqat o‘zining bajarilmagan ishlarini ko‘radi
            return Task.objects.filter(user=user, done=False)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

from rest_framework import viewsets, permissions
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        # Admin bo‘lsa hamma tasklarni ko‘radi
        if user.is_staff or user.is_superuser:
            return Task.objects.all()
        # Oddiy user faqat o‘zining bajarilmagan tasklarini ko‘radi
        return Task.objects.filter(user=user, done=False)

    def perform_create(self, serializer):
        # Yangi task avtomatik userga bog‘lanadi
        serializer.save(user=self.request.user)
