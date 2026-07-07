from django.contrib import admin

from .models import Aluno, Nota


class NotaInline(admin.TabularInline):
    model = Nota
    extra = 1


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "idade", "matricula")
    search_fields = ("nome", "matricula")
    inlines = [NotaInline]


@admin.register(Nota)
class NotaAdmin(admin.ModelAdmin):
    list_display = ("id", "aluno", "valor", "descricao")
    list_filter = ("aluno",)
