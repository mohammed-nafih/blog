
from django.urls import path
from. import views

urlpatterns = [
     path('', views.index_page, name='index_page'),
    path('login', views.login_view, name='login_page'),
    path('signup', views.signup_view, name='signup_page'),
    path('logout/', views.logout_view, name='logout_page'),
    path('contact/', views.contact_view, name='contact_page'),
    

]
