from django.urls import path
from . import views 
urlpatterns = [
    path('page1/', views.page1, name='page1'),
    path('food/',views.food,name='food'),
    path('login/',views.login,name='login'),
    path('regfood/',views.regfood,name='redfood'),
]
    
    
   
