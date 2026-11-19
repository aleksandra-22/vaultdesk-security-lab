from django.db import models
from django.contrib.auth.models import User

class Folder(models.Model):

    name = models.CharField(max_length=255)

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='folders'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        constraints = [
            models.UniqueConstraint(
                fields=['owner', 'name'],
                name='unique_folder_name_per_owner'
            )
        ]

    def __str__(self):
        return self.name

class Document(models.Model):

    title = models.CharField(max_length=255)

    description = models.TextField(blank=True)

    file = models.FileField(
        upload_to='documents/%Y/%m/%d/'
    )

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='documents'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-uploaded_at']

    @property
    def is_image(self):
        return self.file.name.lower().endswith(
            ('.jpg', '.jpeg', '.png', '.gif', '.webp')
        )

    folder = models.ForeignKey(
        Folder,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='documents'
    )

class DocumentShare(models.Model):

    VIEWER = 'viewer'
    EDITOR = 'editor'

    PERMISSION_CHOICES = [
        (VIEWER, 'Viewer'),
        (EDITOR, 'Editor'),
    ]

    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        related_name='shares'
    )

    shared_with = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='shared_documents'
    )

    permission = models.CharField(
        max_length=10,
        choices=PERMISSION_CHOICES,
        default=VIEWER
    )

    shared_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['document', 'shared_with'],
                name='unique_document_share'
            )
        ]

    def __str__(self):
        return f'{self.document.title} shared with {self.shared_with.username}'