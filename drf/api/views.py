from django.shortcuts import render
from django.http import JsonResponse
from django.http import Http404
from students.models import Student
from employees.models import Employees
from .serializers import StudentSerializers, EmployeesSerializers, BlogSerializer, CommentsSerializer
from blog.models import Blog, Comments
from .paginations import CustomPagination
from employees.filters import EmployeeFilter

# rest frame work module
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import mixins, generics, viewsets
from rest_framework.filters import SearchFilter, OrderingFilter


# from rest_framework
# Create your views here.
@api_view(['GET', 'POST'])
def student_view(request):
    if request.method== "GET":
        student= Student.objects.all()
        serializer= StudentSerializers(student, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method== "POST":
        serializer= StudentSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['get', 'PUT', 'DELETE'])     
def student_detail_view(request, pk):
    try:
        student= Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method== 'GET':
        serializer= StudentSerializers(student)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method=='PUT':
        serializer= StudentSerializers(student, data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_426_UPGRADE_REQUIRED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method== 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

class EmployeeView(APIView):
    def get(self, request):
        employees= Employees.objects.all()
        serializer= EmployeesSerializers(employees, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer= EmployeesSerializers(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class EmployeeDetail(APIView):
    def get_object(self, pk):
        try:
            employee= Employees.objects.get(pk=pk)
            return employee
        except Employees.DoesNotExist:
            raise Http404
        
    def get(self, request, pk):
        empolyee= self.get_object(pk)
        serializer= EmployeesSerializers(empolyee)

        return Response(serializer.data)
    
    
    def put(self, request, pk):
        employee= self.get_object(pk)
        serializer= EmployeesSerializers(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)
    
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        employee= self.get_object(pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

# class EmployeesListAndCreateView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset= Employees.objects.all()
#     serializer_class= EmployeesSerializers

#     def get(self, request):
#         return self.list(request)

#     def post(self, request):
#         return self.create(request)
    

# class EmployeesUpdateDetailAndDelelteView(mixins.UpdateModelMixin, mixins.RetrieveModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
#     queryset= Employees.objects.all()
#     serializer_class= EmployeesSerializers
#     def put(self,request, pk):
#         return self.update(request, pk)
#     def get(self, request, *args, **kwargs):
#         return self.retrieve(request, *args, **kwargs)
    
#     def delete(self, request, pk):
#         return self.destroy(request, pk)

# class EmployeesListAndCreateView(generics.ListCreateAPIView):
#     queryset= Employees.objects.all()
#     serializer_class= EmployeesSerializers
#     pagination_class= CustomPagination

# class EmployeesUpdateDetailAndDelelteView(generics.RetrieveUpdateDestroyAPIView):
#     queryset= Employees.objects.all()
#     serializer_class= EmployeesSerializers

# class EmployeeViewset(viewsets.ViewSet):
#     def list(self, request):
#         queryset= Employees.objects.all()
#         serializer= EmployeesSerializers(queryset, many=True)
#         return Response(serializer.data)
    
#     def create(self, request):
#         serializer= EmployeesSerializers(data= request.data)
#         if serializer.is_valid():
#             serializer.save()

#             return Response(serializer.data)
#         return Response(serializer.errors)

class EmployeeViewset(viewsets.ModelViewSet):
    queryset= Employees.objects.all()
    serializer_class= EmployeesSerializers
    pagination_class= CustomPagination
    filterset_class= EmployeeFilter
    # filterset_fields= ['designation']

class BlogView(generics.ListCreateAPIView):
    queryset= Blog.objects.all()
    serializer_class= BlogSerializer
    filter_backends=[SearchFilter, OrderingFilter]
    search_fields= ['blog_title', 'blog_body']
    ordering_fields= ['id', 'blog_title']

class BlogUpdateDetailAndDelelteView(generics.RetrieveUpdateDestroyAPIView):
    queryset= Blog.objects.all()
    serializer_class= BlogSerializer

class CommentView(generics.ListCreateAPIView):
    queryset= Comments.objects.all()
    serializer_class= CommentsSerializer
    lookup_field= 'pk' #if we user slug then loookup_field= 'slug'

class CommentUpdateDetailAndDelelteView(generics.RetrieveUpdateDestroyAPIView):
    queryset= Comments.objects.all()
    serializer_class= CommentsSerializer
    lookup_field= 'pk' #if we user slug then loookup_field= 'slug'
