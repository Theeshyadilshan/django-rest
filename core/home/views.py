from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import viewsets,status
from .models import *
from .serializers import PersonSerializer,LoginSerializer,RegisterSerializer
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication, BasicAuthentication
from django.core.paginator import Paginator

class RegisterAPI(APIView):
    def post(self,request):
        data=request.data
        serializer=RegisterSerializer(data=data)
        if not serializer.is_valid():
            return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response({'message':'user created'},status=status.HTTP_201_CREATED)  
    
class LoginAPI(APIView):
    def post(self,request):
        data=request.data
        serializer=LoginSerializer(data=data)
        if not serializer.is_valid():
            return Response({'message':serializer.errors},status=status.HTTP_400_BAD_REQUEST)
        user=authenticate(username=serializer.data['username'], password=serializer.data['password'])
        if user is None:
            return Response({'message':'no user'},status=status.HTTP_400_BAD_REQUEST)  
        token,_=Token.objects.get_or_create(user=user)
        print(token,_)
        return Response({'message':token.key},status=status.HTTP_200_OK)  
        

@api_view(['GET','POST'])
def index(request):
    if request.method=='GET':
        courses = {'course_name': 'Python',
               'learn': ['rest', 'django']}
        return Response(courses)
    elif request.method=='POST':
        data=request.data
        print(data)
        return Response()
    

@api_view(['GET','POST','PUT','PATCH','DELETE'])   
def person(request):
    if request.method=='GET':
        obj=Person.objects.filter(color__isnull=False)
        serializer=PersonSerializer(obj,many=True)
        return Response(serializer.data)
    elif request.method=='POST':
        data=request.data
        serializer=PersonSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    elif request.method=='PUT':
        data=request.data
        obj=Person.objects.get(id=data['id'])
        serializer=PersonSerializer(obj,data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    elif request.method=='PATCH':
        data=request.data
        obj=Person.objects.get(id=data['id'])
        serializer=PersonSerializer(obj,data=data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    else:
        data=request.data
        obj=Person.objects.get(id=data['id'])
        obj.delete()
        return Response({'message':'deleted'})

@api_view(['POST'])
def login(request):
    data=request.data
    serializer=LoginSerializer(data=data)
    if serializer.is_valid():
        print(serializer.data)
        return Response({'message':'success'},status=status.HTTP_200_OK)
    return Response(serializer.errors)

class PersonAPI(APIView):
    permission_classes=[IsAuthenticated]
    authentication_classes=[TokenAuthentication]
    def get(self,request):
        obj=Person.objects.filter(color__isnull=False)
        page=request.GET.get('page',1)
        page_size=3
        paginator=Paginator(obj,page_size)
        serializer=PersonSerializer(paginator.page(page),many=True)
        return Response(serializer.data)
    def post(self,request):
        return Response({'message':'post'})
    def put(self,request):
        return Response({'message':'put'})
    def patch(self,request):
        return Response({'message':'patch'})
    def delete(self,request):
        return Response({'message':'delete'})

class PersonViewSet(viewsets.ModelViewSet):
    serializer_class=PersonSerializer
    queryset=Person.objects.all()