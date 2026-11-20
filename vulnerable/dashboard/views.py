from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from documents.models import Document, DocumentShare
from .forms import AccountSettingsForm

@login_required
def home(request):

    total_documents = Document.objects.filter(
        owner=request.user
    ).count()

    total_storage = sum(
        document.file.size
        for document in Document.objects.filter(owner=request.user)
        if document.file
    )

    shared_documents = DocumentShare.objects.filter(
        document__owner=request.user
    ).count()

    recent_documents = Document.objects.filter(
        owner=request.user
    ).order_by('-uploaded_at')[:5]

    context = {
        'total_documents': total_documents,
        'total_storage': round(total_storage / (1024 * 1024), 2),
        'shared_documents': shared_documents,
        'recent_documents': recent_documents,
    }

    return render(request, 'dashboard/home.html', context)

@login_required
def account_settings(request):

    if request.method == 'POST':
        form = AccountSettingsForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your account details have been updated.'
            )
            return redirect('settings')

    else:
        form = AccountSettingsForm(instance=request.user)

    return render(
        request,
        'dashboard/settings.html',
        {'form': form}
    )

@login_required
def change_password(request):

    if request.method == 'POST':
        form = PasswordChangeForm(
            user=request.user,
            data=request.POST
        )

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)

            messages.success(
                request,
                'Your password has been changed successfully.'
            )

            return redirect('settings')

    else:
        form = PasswordChangeForm(user=request.user)

    return render(
        request,
        'dashboard/change_password.html',
        {'form': form}
    )
