from TaskApp.models import User, Task
from rest_framework import serializers
from django.http import Http404, HttpResponseBadRequest
from django.contrib.auth import authenticate
from django.contrib.auth.hashers import make_password 

class UserRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "password"]
        extra_kwargs = {
            'password' : {
                'write_only' : True,
                'style' : {'input_type' : 'password'}
                },
        }

    def create(self, validated_data):
    
        password = validated_data.get('password')
        #['is_active'] = True
        if len(password) < 8:
            raise serializers.ValidationError("The password is too short!")
        return User.objects.create_user(**validated_data)
    


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})

    def validate(self, attrs):

        username = attrs.get("username")
        password = attrs.get("password")

        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise serializers.ValidationError("invalid credentials")
        else:
            raise serializers.ValidationError("please provide credentials")
        attrs['user'] = user
        return attrs

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["user", "title", "description", "created_at", "is_complete"]
    