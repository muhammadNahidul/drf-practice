import django_filters
from .models import Employees


class EmployeeFilter(django_filters.FilterSet):
    designation= django_filters.CharFilter(field_name='designation', lookup_expr='icontains')
    name= django_filters.CharFilter(field_name='name', lookup_expr='icontains')
    emply_id = django_filters.RangeFilter(field_name='emply_id')
    class Meta:
        model= Employees
        fields= ['designation', 'name', 'emply_id']