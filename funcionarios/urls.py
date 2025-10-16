from django.contrib.auth import views as auth_views
from django.urls import path
from django.views.generic import TemplateView

from .views import PainelView, PerfilView

urlpatterns = [
    path('painel/', PainelView.as_view(), name='painel'),
    path('perfil/', PerfilView.as_view(), name='perfil'),
    path('login/', auth_views.LoginView.as_view(template_name='funcionarios/login.html', next_page='painel'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('', TemplateView.as_view(template_name='base.html'), name='home'),
]