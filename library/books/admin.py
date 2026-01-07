from django.contrib import admin
from .models import Book

# Enregistrer le modèle Book pour qu'il apparaisse dans l'admin
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'published_year')  # colonnes affichées
    search_fields = ('title', 'author')  # barre de recherche
