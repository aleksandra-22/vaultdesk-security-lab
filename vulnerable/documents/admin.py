from django.contrib import admin
from .models import Document, Folder, DocumentShare

admin.site.register(Folder)
admin.site.register(DocumentShare)

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'owner',
        'uploaded_at',
        'updated_at',
    )

    list_filter = ('uploaded_at',)

    search_fields = ('title', 'owner__username')