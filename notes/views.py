from rest_framework import filters,viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Note
from .serializers import NoteSerializer
class NoteViewSet(viewsets.ModelViewSet):
    serializer_class=NoteSerializer
    permission_classes=[IsAuthenticated]
    filter_backends=[filters.SearchFilter,filters.OrderingFilter]
    search_fields=["title","content"]
    ordering_fields=["created_at","updated_at","title"]
    def get_queryset(self):
        # Users can only access their own notes
        return Note.objects.filter(owner=self.request.user)
    def perform_create(self,serializer):
        serializer.save(owner=self.request.user)
