import random

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, SetPasswordForm
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.urls import reverse

from .models import PasswordResetCode


User = get_user_model()


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created.')
            return redirect('accounts:login')

    else:
        form = UserCreationForm()

    return render(request, 'accounts/register.html', {'form': form})


def password_reset(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        user = User.objects.filter(username=username).first()

        if user:
            code = f"{random.randint(0, 9999):04d}"

            PasswordResetCode.objects.create(
                user=user,
                code=code
            )
            
            # Local lab testing only: expose the code for now.
            print(f"Password reset code for {username}: {code}")

            return redirect(
                f"{reverse('accounts:password_reset_confirm')}?username={username}"
            )

        messages.success(
            request,
            'If the account exists, a reset code has been generated.'
        )

    return render(request, 'accounts/password_reset.html')


def password_reset_confirm(request):
    verified_user_id = request.session.get(
        'password_reset_verified_user_id'
    )

    if verified_user_id:
        user = User.objects.filter(pk=verified_user_id).first()

        if not user:
            request.session.pop(
                'password_reset_verified_user_id',
                None
            )
            return redirect('accounts:password_reset')

        if request.method == 'POST':
            form = SetPasswordForm(user, request.POST)

            if form.is_valid():
                form.save()

                PasswordResetCode.objects.filter(user=user).delete()

                request.session.pop(
                    'password_reset_verified_user_id',
                    None
                )

                messages.success(
                    request,
                    'Your password has been reset.'
                )

                return redirect('accounts:login')

        else:
            form = SetPasswordForm(user)

        return render(
            request,
            'accounts/password_reset_confirm.html',
            {
                'form': form,
                'verified': True
            }
        )

    # Stage 1: Verify the four-digit code.
    if request.method == 'POST':
        username = request.POST.get('username')
        code = request.POST.get('code')

        reset_code = PasswordResetCode.objects.filter(
            user__username=username,
            code=code
        ).first()

        if reset_code:
            request.session['password_reset_verified_user_id'] = (
                reset_code.user_id
            )

            return render(
                request,
                'accounts/password_reset_confirm.html',
                {
                    'form': SetPasswordForm(reset_code.user),
                    'verified': True
                }
            )

        return render(
            request,
            'accounts/password_reset_confirm.html',
            {
                'invalid_code': True,
                'username': username
            }
        )

    return render(request, 'accounts/password_reset_confirm.html')
