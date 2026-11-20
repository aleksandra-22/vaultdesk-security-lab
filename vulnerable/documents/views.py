from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import FileResponse, Http404, request
from django.views.decorators.http import require_POST
from django.db.models import Q
from .forms import DocumentForm, FolderForm, DocumentShareForm
from .models import Document, Folder, DocumentShare

@login_required
def upload_document(request):

    if request.method == 'POST':
        form = DocumentForm(
            request.POST,
            request.FILES,
            user=request.user
        )

        if form.is_valid():
            document = form.save(commit=False)
            document.owner = request.user
            document.save()

            return redirect('documents:my_documents')

    else:
        form = DocumentForm(user=request.user)

    return render(request, 'documents/upload.html', {'form': form})

@login_required
def my_documents(request):
    documents = Document.objects.filter(owner=request.user)

    return render(
        request,
        'documents/my_documents.html',
        {'documents': documents}
    )

@login_required
def download_document(request, document_id):

    document = Document.objects.filter(
        id=document_id
    ).filter(
        Q(owner=request.user) |
        Q(shares__shared_with=request.user)
    ).distinct().first()

    if not document:
        raise Http404("Document not found")

    return FileResponse(
        document.file.open('rb'),
        as_attachment=True,
        filename=document.file.name.split('/')[-1]
    )

@login_required
@require_POST
def delete_document(request, document_id):
    document = Document.objects.filter(
        id=document_id,
        owner=request.user
    ).first()

    if not document:
        raise Http404("Document not found")

    document.file.delete(save=False)
    document.delete()

    return redirect('documents:my_documents')

@login_required
def document_detail(request, document_id):

    document = Document.objects.filter(
        id=document_id
    ).filter(
        Q(owner=request.user) |
        Q(shares__shared_with=request.user)
    ).distinct().first()

    is_owner = document.owner == request.user

    can_edit = is_owner or document.shares.filter(
        shared_with=request.user,
        permission=DocumentShare.EDITOR
    ).exists()

    if not document:
        raise Http404("Document not found")

    return render(
        request,
        'documents/detail.html',
        {
            'document': document,
            'is_owner': is_owner,
            'can_edit': can_edit,
        }
    )

@login_required
def edit_document(request, document_id):
    document = Document.objects.filter(
        id=document_id
    ).filter(
        Q(owner=request.user) |
        Q(
            shares__shared_with=request.user,
            shares__permission=DocumentShare.EDITOR
        )
    ).distinct().first()

    if not document:
        raise Http404("Document not found")

    if request.method == 'POST':
        form = DocumentForm(
            request.POST,
            instance=document,
            user=request.user
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Document updated successfully.')
            return redirect('documents:detail', document_id=document.id)
    else:
        form = DocumentForm(
            instance=document,
            user=request.user
        )

    return render(
        request,
        'documents/edit.html',
        {
            'form': form,
            'document': document
        }
    )

@login_required
def create_folder(request):

    if request.method == 'POST':
        form = FolderForm(request.POST)

        if form.is_valid():
            folder = form.save(commit=False)
            folder.owner = request.user
            folder.save()

            messages.success(request, 'Folder created successfully.')
            return redirect('documents:my_documents')

    else:
        form = FolderForm()

    return render(
        request,
        'documents/create_folder.html',
        {'form': form}
    )

@login_required
def my_documents(request):

    search_query = request.GET.get('q', '')

    documents = Document.objects.filter(owner=request.user)

    if search_query:
        documents = documents.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    folders = Folder.objects.filter(owner=request.user)

    return render(
        request,
        'documents/my_documents.html',
        {
            'documents': documents,
            'folders': folders,
            'search_query': search_query,
        }
    )

@login_required
def folder_detail(request, folder_id):
    folder = Folder.objects.filter(
        id=folder_id,
        owner=request.user
    ).first()

    if not folder:
        raise Http404("Folder not found")

    documents = Document.objects.filter(
        folder=folder,
        owner=request.user
    )

    return render(
        request,
        'documents/folder_detail.html',
        {
            'folder': folder,
            'documents': documents,
        }
    )

@login_required
def rename_folder(request, folder_id):
    folder = Folder.objects.filter(
        id=folder_id,
        owner=request.user
    ).first()

    if not folder:
        raise Http404("Folder not found")

    if request.method == 'POST':
        form = FolderForm(request.POST, instance=folder)

        if form.is_valid():
            form.save()
            messages.success(request, 'Folder renamed successfully.')
            return redirect(
                'documents:folder_detail',
                folder_id=folder.id
            )
    else:
        form = FolderForm(instance=folder)

    return render(
        request,
        'documents/rename_folder.html',
        {
            'form': form,
            'folder': folder,
        }
    )

@login_required
@require_POST
def delete_folder(request, folder_id):
    folder = Folder.objects.filter(
        id=folder_id,
        owner=request.user
    ).first()

    if not folder:
        raise Http404("Folder not found")

    folder.delete()

    messages.success(
        request,
        'Folder deleted successfully. Your documents were preserved.'
    )

    return redirect('documents:my_documents')

@login_required
def share_document(request, document_id):

    document = Document.objects.filter(
        id=document_id,
        owner=request.user
    ).first()

    if not document:
        raise Http404("Document not found")

    if request.method == 'POST':
        form = DocumentShareForm(
            request.POST,
            user=request.user,
            document=document
        )

        if form.is_valid():
            share = form.save(commit=False)
            share.document = document
            share.save()

            messages.success(
                request,
                'Document shared successfully.'
            )

            return redirect(
                'documents:detail',
                document_id=document.id
            )

    else:
        form = DocumentShareForm(
            user=request.user,
            document=document
        )

    return render(
        request,
        'documents/share_document.html',
        {
            'form': form,
            'document': document,
        }
    )

@login_required
def shared_with_me(request):
    shares = DocumentShare.objects.filter(
        shared_with=request.user
    ).select_related('document', 'document__owner')

    return render(
        request,
        'documents/shared_with_me.html',
        {'shares': shares}
    )

@login_required
@require_POST
def revoke_access(request, document_id, share_id):

    document = Document.objects.filter(
        id=document_id,
        owner=request.user
    ).first()

    if not document:
        raise Http404("Document not found")

    share = DocumentShare.objects.filter(
        id=share_id,
        document=document
    ).first()

    if not share:
        raise Http404("Share not found")

    share.delete()

    messages.success(
        request,
        'Document access revoked successfully.'
    )

    return redirect(
        'documents:manage_shares',
        document_id=document.id
    )

@login_required
def manage_shares(request, document_id):

    document = Document.objects.filter(
        id=document_id,
        owner=request.user
    ).first()

    if not document:
        raise Http404("Document not found")

    shares = DocumentShare.objects.filter(
        document=document
    ).select_related('shared_with')

    return render(
        request,
        'documents/manage_shares.html',
        {
            'document': document,
            'shares': shares,
        }
    )
