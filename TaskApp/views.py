from django.shortcuts import render
from TaskApp.models import User, Task
from TaskApp.serializers import UserLoginSerializer, UserRegistrationSerializer,TaskSerializer
from rest_framework import mixins, generics, status
from django.http import Http404, HttpResponseBadRequest, HttpResponse, HttpResponseRedirect
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated 
from django.contrib.auth import login

class RegistrationView(generics.GenericAPIView, mixins.CreateModelMixin):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
     
class LoginView(generics.GenericAPIView, mixins.RetrieveModelMixin): 
    serializer_class = UserLoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data = request.data)
        serializer.is_valid(raise_exception = True)
        user = serializer.validated_data['user']
        login(request, user)
        return Response({"message" : "Login Successfully", "redirect_to" :'tasks/'},  status=status.HTTP_200_OK)
        
            

class TaskListView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Task.objects.filter(user = self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Task.objects.filter(user = self.request.user)
 