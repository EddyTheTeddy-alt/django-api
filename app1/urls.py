
from django.urls import path
from . import views


urlpatterns = [
        path('api/', views.MyView.as_view(),name='myview'),
        path('api/<int:pk>/', views.MyView.as_view(),name='myview'),
]
