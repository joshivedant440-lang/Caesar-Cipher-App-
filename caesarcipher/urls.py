from django.urls import path,include
from . import views


urlpatterns= [

    path('',views.fun, name= 'home'),
    path('caesar-cipher/',views.cipher, name= 'caesar-cipher'),
    
    
]