from django.shortcuts import render
from django.core.serializers import serialize
from .models import Oquvmarkaz
from .serializer import OquvmarkazSerializer
from rest_framework import mixins
from rest_framework.generics import GenericAPIView
# Create your views here.

class OquvmarkazListCreate(mixins.ListModelMixin,mixins.CreateModelMixin,GenericAPIView):
    queryset = Oquvmarkaz.objects.all()
    serializer_class = OquvmarkazSerializer

    def get(self,request):
        return self.list(request)

    def post(self,request):
        return self.create(request)


class OquvmazkarDetailUpdateDelete(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,GenericAPIView):
    queryset = Oquvmarkaz.objects.all()
    serializer_class = OquvmarkazSerializer

    def get(self,request,pk):
        return self.retrieve(request,pk = pk)

    def put(self,request,pk):
        return self.update(request,pk = pk)

    def patch(self,request,pk):
        return self.partial_update(request,pk = pk)

    def delete(self, request,pk):
        return self.destroy(request,pk = pk)
