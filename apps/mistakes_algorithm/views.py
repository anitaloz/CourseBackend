from rest_framework import generics, parsers
from .models import UserCode
from .serializers import UserCodeSerializer

class CodeUploadView(generics.CreateAPIView):
    queryset = UserCode.objects.all()
    serializer_class = UserCodeSerializer
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]