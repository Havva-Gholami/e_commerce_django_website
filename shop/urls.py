from django.urls import path, include
from .views import helloworld, about, login_user, logout_user, signup_user, product

urlpatterns = [
    path('', helloworld, name="home"),
    path('about/', about, name="about"),
    path('login/', login_user, name="login"),
    path('logout/', logout_user, name="logout"),
    path('signup/', signup_user, name="signup"),
    path('product/<int:pk>', product, name="product"),

]
