from django.db import models
from django.contrib.auth.models import User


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