from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from documents.models import Document, DocumentShare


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
