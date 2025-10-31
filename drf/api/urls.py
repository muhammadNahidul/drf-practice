from django.urls import path, include
from . import views

from rest_framework.routers import DefaultRouter

router= DefaultRouter()
router.register('employees', views.EmployeeViewset, basename='employee')

urlpatterns = [
    path('student/', views.student_view),
    path('student/<int:pk>/', views.student_detail_view),
    # path('employees/', views.EmployeesListAndCreateView.as_view()),
    # path('employees/<int:pk>/', views.EmployeesUpdateDetailAndDelelteView.as_view()),
    path('', include(router.urls)),

    path('blog/', views.BlogView.as_view()),
    path('blog/<int:pk>/', views.BlogUpdateDetailAndDelelteView.as_view()),
    path('comment/', views.CommentView.as_view()),
    path('comment/<int:pk>/', views.CommentUpdateDetailAndDelelteView.as_view()),

]
