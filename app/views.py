from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView

from app.form import ContactForm
from app.models import ProductDetail


class IndexView(TemplateView):
    template_name = 'index.html'
class MahsulotlarView(TemplateView):
    template_name = 'mahsulotlar.html'
class BlogView(TemplateView):
    template_name = 'blog.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['Product'] = ProductDetail.objects.all()
        return context

class BlogView1(TemplateView):
    template_name = 'blog-detail.html'

    def product_detail(request):
        product = ProductDetail.objects.first()  # или .get(id=1)
        return render(request, 'template.html', {'product': product})

class AboutView(TemplateView):
    template_name = 'biz-haqimizda.html'


class AloqaView(TemplateView):
    template_name = 'aloqa.html'

class AloqaContactView(FormView):
    form_class = ContactForm
    success_url = reverse_lazy('aloqa')

    def form_valid(self, form):
        form.save()
        response = super().form_valid(form)
        response['Location'] += '#contact'
        return response

class BlogDetailView(TemplateView):
    template_name = 'blog-detail.html'

class SavatchaView(TemplateView):
    template_name = 'savatcha.html'

class LoginView(TemplateView):
    template_name = 'login.html'
class ConfirmPasswordView(TemplateView):
    template_name = 'confirm-password.html'
class ConfrimView(TemplateView):
    template_name = 'confrim-password.html'
class ForgotPasswordView(TemplateView):
    template_name = 'forgot-password.html'
class RegisterView(TemplateView):
    template_name = 'register.html'