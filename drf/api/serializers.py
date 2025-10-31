from rest_framework import serializers
from students.models import Student
from employees.models import Employees
from blog.models import Blog, Comments

class StudentSerializers(serializers.ModelSerializer):

    class Meta:
        model= Student
        fields= '__all__'


class EmployeesSerializers(serializers.ModelSerializer):
    class Meta:
        model= Employees
        fields= '__all__'



class CommentsSerializer(serializers.ModelSerializer):
    class Meta:
        model= Comments
        fields= '__all__' 



class BlogSerializer(serializers.ModelSerializer):
    comments= CommentsSerializer(many= True, read_only= True)

    class Meta:
        model= Blog
        fields= '__all__' 

