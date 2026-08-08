from django.shortcuts import render
from core.serializers import RegisterSerializer , XarajatSerializer
from rest_framework.generics import CreateAPIView  , ListCreateAPIView , RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated , BasePermission
from core.models import Xarajat
# Create your views here.

class IsAuthor(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.foydalanuvchi == request.user


class RegisterAPIView(CreateAPIView):
    serializer_class = RegisterSerializer


class XarajatListCreateAPIView(ListCreateAPIView):
    queryset = Xarajat.objects.all()
    serializer_class = XarajatSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset =  super().get_queryset()
        queryset =  queryset.filter(foydalanuvchi = self.request.user)

        kategoriya = self.request.query_params.get('kategoriya')
        min_summa =  self.request.query_params.get('min_summa')
        max_summa =  self.request.query_params.get('max_summa')
        sana =  self.request.query_params.get('sana')

        if kategoriya:
            queryset = queryset.filter(kategoriya = kategoriya)

        if min_summa:
            queryset = queryset.filter(summa__gte = min_summa)

        if max_summa:
            queryset = queryset.filter(summa__lte = max_summa)

        if sana:
            queryset = queryset.filter(sana = sana)

        return queryset


    def perform_create(self, serializer):
        return serializer.save(foydalanuvchi = self.request.user)



class XarajatRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Xarajat.objects.all()
    serializer_class = XarajatSerializer
    permission_classes = [IsAuthor]

    