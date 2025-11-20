from rest_framework import viewsets, status, generics
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from django.utils import timezone
from django.db import transaction

from .models import Quote, RandomQuoteSelection
from .serializers import QuoteSerializer, RegisterSerializer
from .permissions import Readpermission

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

class QuoteViewSet(viewsets.ModelViewSet):
    queryset = Quote.objects.all().order_by("-created_at")
    serializer_class = QuoteSerializer
    permission_classes = [IsAuthenticated, Readpermission]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class RandomQuoteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        today = timezone.localdate()
        existing = RandomQuoteSelection.objects.filter(user=user, date=today).select_related("quote").first()
        if existing:
            quote = existing.quote
            serializer = QuoteSerializer(quote)
            return Response(serializer.data)
        quote_obj = Quote.objects.order_by('?').first()
        if not quote_obj:
            return Response({"detail": "Quote mavjud emas."}, status=status.HTTP_404_NOT_FOUND)
        try:
            with transaction.atomic():
                selection, created = RandomQuoteSelection.objects.get_or_create(
                    user=user,
                    date=today,
                    defaults={"quote": quote_obj}
                )
                quote = selection.quote
        except Exception:
            selection = RandomQuoteSelection.objects.filter(user=user, date=today).select_related("quote").first()
            if selection:
                quote = selection.quote
            else:
                return Response({"detail": "xatolik yuz berdi"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        serializer = QuoteSerializer(quote)
        return Response(serializer.data)