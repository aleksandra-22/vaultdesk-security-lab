from django.urls import path
from . import views

app_name = 'documents'

urlpatterns = [
    path('', views.my_documents, name='my_documents'),
    path('upload/', views.upload_document, name='upload'),
    path(
        '<int:document_id>/download/',
        views.download_document,
        name='download'
    ),
    path(
        '<int:document_id>/delete/',
        views.delete_document,
        name='delete'
    ),
    path(
        '<int:document_id>/',
        views.document_detail,
        name='detail'
    ),
    path(
        '<int:document_id>/edit/',
        views.edit_document,
        name='edit'
    ),
]
