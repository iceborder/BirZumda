from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from app.views import IndexView, MahsulotlarView, BlogView, AboutView, AloqaView, BlogDetailView, AloqaContactView, \
    SavatchaView, LoginView, ConfrimView, ConfirmPasswordView, ForgotPasswordView, RegisterView
from root import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='index'),
    path('mahsulotlar/', MahsulotlarView.as_view(), name='mahsulotlar'),
    path('blog/', BlogView.as_view(), name='blog'),
    path('about/', AboutView.as_view(), name='about'),
    path('aloqa/', AloqaView.as_view(), name='aloqa'),
    path('blogdetail/', BlogDetailView.as_view(), name='blogdetail'),
    path('Contact/', AloqaContactView.as_view(), name='aloqacontact'),
    path('savaycha/', SavatchaView.as_view(), name='savaycha'),
    path('login/', LoginView.as_view(), name='login'),
    path('confrim/', ConfrimView.as_view(), name='confrim'),
    path('confirm/', ConfirmPasswordView.as_view(), name='confirm'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('register/', RegisterView.as_view(), name='register'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
