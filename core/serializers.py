from rest_framework import serializers
from django.contrib.auth import get_user_model
from core.models import Xarajat

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id' , 'username' , 'first_name' , 'last_name' , 'telefon_raqami' , 'tugilgan_sana' , 'password']

        extra_kwargs = {
            'password' : {
                'write_only' : True
            }
        }

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class XarajatSerializer(serializers.ModelSerializer):

    class Meta:
        model = Xarajat
        fields = ['id' ,"nomi" , 'summa' , 'kategoriya' , 'izoh' , 'sana' , 'yaratilgan_sana' , 'foydalanuvchi']
        read_only_fields = ['id' , 'yaratilgan_sana' , 'foydalanuvchi']