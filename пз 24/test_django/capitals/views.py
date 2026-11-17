from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Capital
from .serializers import CapitalSerializer


class CapitalList(APIView):
    def get(self, request):
        queryset = Capital.objects.all()
        serializer_for_queryset = CapitalSerializer(
            instance=queryset,
            many=True
        )
        return Response(serializer_for_queryset.data)
