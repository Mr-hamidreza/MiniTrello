from django.views.generic import CreateView
from rest_framework.permissions import IsAuthenticated
from .serializers import BoardSerializer
from .models import Board

class BoardCreateView(CreateView):
    queryset = Board.objects.all()
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner = self.request.user)