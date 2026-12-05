import logging

from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.shortcuts import redirect

from .forms import RegistrationForm


logger = logging.getLogger('django.security')


class MonitoredLoginView(auth_views.LoginView):
    def form_invalid(self, form):
        if form.non_field_errors():
            logger.warning(
                'Failed login attempt for username=%s from ip=%s',
                form.cleaned_data.get('username', '<unknown>'),
                self.request.META.get('REMOTE_ADDR', '<unknown>'),
            )
        return super().form_invalid(form)


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('accounts:login')
    else:
        form = RegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'accounts/dashboard.html')
