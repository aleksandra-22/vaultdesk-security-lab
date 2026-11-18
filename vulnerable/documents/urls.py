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
        'folders/<int:folder_id>/',
        views.folder_detail,
        name='folder_detail'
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
    path('folders/create/', views.create_folder, name='create_folder'),
    path(
        'folders/<int:folder_id>/rename/',
        views.rename_folder,
        name='rename_folder'
    ),
    path(
        'folders/<int:folder_id>/delete/',
        views.delete_folder,
        name='delete_folder'
    ),
]
