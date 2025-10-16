from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

class PainelView(LoginRequiredMixin, TemplateView):
    template_name = 'funcionarios/painel.html'
    login_url = 'login'  # opcional

class PerfilView(LoginRequiredMixin, TemplateView):
    template_name = 'funcionarios/perfil.html'
    login_url = 'login'
