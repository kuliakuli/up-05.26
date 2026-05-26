from django.contrib import admin
from django.urls import path
from timemanage import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('take_task/<int:task_id>/', views.take_task, name='take_task'),
    path('add_comment/<int:task_id>/', views.add_comment, name='add_comment'),
    path('create_task/', views.create_task, name='create_task'),
    path('complete_task/<int:task_id>/', views.complete_task, name='complete_task'),
]