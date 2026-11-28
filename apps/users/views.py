from allauth.account.models import EmailAddress
from allauth.account.views import SignupView
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.utils.translation import gettext_lazy as _

from .auto_login import clear_suppress_cookie, is_auto_login_enabled
from .forms import CustomUserChangeForm
from .helpers import require_email_confirmation, user_has_confirmed_email_address
from .models import CustomUser


class AccountSignupView(SignupView):
    """Public signup using TermsSignupForm."""


def enable_dev_auto_login(request: HttpRequest) -> HttpResponse:
    """Re-enable sandbox auto-login after the user logged out to test anonymous flows."""
    if not is_auto_login_enabled():
        return redirect("web:home")
    response = redirect("web:home")
    clear_suppress_cookie(response)
    return response


@login_required
def profile(request) -> HttpResponse:
    if request.method == "POST":
        form = CustomUserChangeForm(request.POST, instance=request.user)
        if form.is_valid():
            user = form.save(commit=False)
            user_before_update = CustomUser.objects.get(pk=user.pk)
            email_changed = user_before_update.email != user.email
            need_to_confirm_email = (
                email_changed
                and require_email_confirmation()
                and not user_has_confirmed_email_address(user, user.email)
            )
            if need_to_confirm_email:
                new_email = user.email
                # don't change it but instead rely on allauth to send a confirmation email.
                # email will be changed by signal when confirmed
                EmailAddress.objects.add_email(request, user, new_email, confirm=True)
                # revert the email to the original value until confirmation is completed
                user.email = user_before_update.email
                # recreate the form to avoid populating the previous email in the returned page
                form = CustomUserChangeForm(instance=user)
            user.save()

            if email_changed and not need_to_confirm_email:
                # email changed to an address the user already owns; keep allauth's primary
                # EmailAddress in sync (the email_confirmed signal handles the new-email case)
                email_address = EmailAddress.objects.filter(user=user, email__iexact=user.email).first()
                if email_address:
                    email_address.set_as_primary()
            messages.success(request, _("Account successfully saved."))
    else:
        form = CustomUserChangeForm(instance=request.user)
    return render(
        request,
        "account/profile.html",
        {
            "form": form,
            "active_tab": "profile",
            "page_title": _("Account"),
        },
    )
