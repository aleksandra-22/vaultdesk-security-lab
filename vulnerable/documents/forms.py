from django import forms
from django.contrib.auth.models import User
from .models import Document, Folder, DocumentShare

class DocumentForm(forms.ModelForm):

    class Meta:
        model = Document
        fields = ['title', 'description', 'file', 'folder']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')

        super().__init__(*args, **kwargs)

        self.fields['folder'].queryset = Folder.objects.filter(
            owner=user
        )

        self.fields['folder'].required = False

class FolderForm(forms.ModelForm):

    class Meta:
        model = Folder
        fields = ['name']

class DocumentShareForm(forms.ModelForm):

    class Meta:
        model = DocumentShare
        fields = ['shared_with', 'permission']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        document = kwargs.pop('document')

        super().__init__(*args, **kwargs)

        existing_shares = DocumentShare.objects.filter(
            document=document
        ).values_list('shared_with_id', flat=True)

        self.fields['shared_with'].queryset = User.objects.exclude(
            id=user.id
        ).exclude(
            id__in=existing_shares
        )
