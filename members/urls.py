from django.urls import path
from . import views

urlpatterns = [
    path('', views.member_list, name='member_list'),
    # alias path - sometimes spelled out as "memberlist"
    path('memberlist/', views.member_list, name='member_list_alias'),
    path('add/', views.member_create, name='member_add'),
    path('edit/<int:pk>/', views.member_update, name='member_edit'),
    path('delete/<int:pk>/', views.member_delete, name='member_delete'),
    path('feedback/', views.feedback_view, name='feedback'),
]