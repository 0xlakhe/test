from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import viewsets
from .models import ClientProject
from .serializers import ClientProjectSerializer
# Create your views here.


def home_view(request):
    return HttpResponse("<h1>Hello</h1>")


class ClientProjectSerializer(viewsets.ModelViewSet):
    queryset = ClientProject.obects.all
    serializer_class = ClientProjectSerializer
