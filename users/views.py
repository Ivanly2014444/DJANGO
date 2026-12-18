from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.core.mail import send_mail
from .forms import CustomUserCreationForm, CustomAuthenticationForm
import logging

logger = logging.getLogger(__name__)

class RegisterView(CreateView):
    template_name = 'users/register.html'
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('catalog:products_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        self.send_welcome_email(self.object.email)
        return response

    def send_welcome_email(self,user_email):
        subject = 'Hello in our service'
        message = 'Ty for register'
        from_email = 'litnev.ivan@yandex.ru'
        try:
            send_mail(subject,message,from_email,[user_email])
        except Exception as exc:
            logger.exception("Не удалось отправить письмо на %s: %s", user_email, exc)

class CustomLoginView(LoginView):
    template_name = "users/login.html"
    authentication_form = CustomAuthenticationForm
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy("catalog:products_list")
