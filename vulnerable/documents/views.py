from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import FileResponse, Http404
from django.views.decorators.http import require_POST
from .forms import DocumentForm
from .models import Document

@login_required
def upload_document(request):

    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)

        if form.is_valid():
            document = form.save(commit=False)
            document.owner = request.user
            document.save()

            return redirect('documents:my_documents')

    else:
        form = DocumentForm()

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
        form = DocumentForm(request.POST, instance=document)

        if form.is_valid():
            form.save()
            messages.success(request, 'Document updated successfully.')
            return redirect(
                'documents:detail',
                document_id=document.id
            )

    else:
        form = DocumentForm(instance=document)

    return render(
        request,
        'documents/edit.html',
        {
            'form': form,
            'document': document
        }
    )