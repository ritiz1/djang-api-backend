from django.urls import path 
from . import views
urlpatterns = [
    path('',views.ItemList.as_view()),
    path('api/items',views.ItemList.as_view()),
    path('add/', views.ItemList.as_view()),
    path ('items/<int:pk>/',views.ItemDetail.as_view())
]