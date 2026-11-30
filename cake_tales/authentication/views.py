from django.shortcuts import render
from rest_framework.views import APIView
from django.contrib.auth import authenticate 
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import ProfileSerializer
from cake_tales.utils import send_email

class LoginView(APIView):
    def post(self, request,*args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username,password=password)
        if user :
            refresh_token = RefreshToken.for_user(user) #class method to generate refresh token for user
            access_token = refresh_token.access_token
            data = {'access_token':str(access_token),'refresh_token':str(refresh_token)} #access token and refresh token are not json serializable so we need to convert then into string
            status = 200
        else:
            data = {'msg':'Invalid username or password'}
            status = 400
        return Response(data,status)

class RegisterView(APIView):
    serializer_class = ProfileSerializer 
    def post(self,request,*args,**kwargs):
        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():
            username = serializer.validated_data.get('username')
            password = serializer.validated_data.get('password')
            user = serializer.save()
            user.email = username
            user.set_password(password)
            user.save()
            
            recipient = user.email
            subject = 'Cake Tales | Successful Registration'
            template = 'emails/registration.html'
            context = {'name':user.first_name}
            send_email(recipient,subject,template,context)
            data = {'msg':'user created successfully'}
            return Response(data,status = 201)
        return Response(serializer.errors,status=400)