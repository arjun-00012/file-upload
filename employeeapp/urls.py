from django.urls import path

from . import views


urlpatterns = [

    path('', views.upload_employee, name='upload'),

    path(
        'employees/',
        views.employee_list,
        name='employee_list'
    ),

]