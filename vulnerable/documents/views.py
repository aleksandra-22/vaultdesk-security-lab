from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import FileResponse, Http404, request
from django.views.decorators.http import require_POST
from .forms import DocumentForm, FolderForm
from .models import Document, Folder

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
        id=document_id,
        owner=request.user
    ).first()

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
        id=document_id,
        owner=request.user
    ).first()

    if not document:
        raise Http404("Document not found")

    return render(
        request,
        'documents/detail.html',
        {'document': document}
    )

@login_required
def edit_document(request, document_id):
    document = Document.objects.filter(
        id=document_id,
        owner=request.user
    ).first()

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
    documents = Document.objects.filter(owner=request.user)
    folders = Folder.objects.filter(owner=request.user)

    return render(
        request,
        'documents/my_documents.html',
        {
            'documents': documents,
            'folders': folders,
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