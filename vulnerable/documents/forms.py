from django import forms
from .models import Document, Folder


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