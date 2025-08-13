from django.contrib import admin
from .models import BoletimDeOcorrencia

@admin.register(BoletimDeOcorrencia)
class BoletimDeOcorrenciaAdmin(admin.ModelAdmin):
    """
    Configuração da interface de administração para Boletins de Ocorrência.
    """
    list_display = ('protocolo', 'local', 'data_ocorrencia', 'policial_responsavel', 'data_registro')
    list_filter = ('data_ocorrencia', 'policial_responsavel')
    search_fields = ('protocolo', 'local', 'descricao')
    date_hierarchy = 'data_ocorrencia'
    ordering = ('-data_ocorrencia',)
    fieldsets = (
        ('Informações Principais', {
            'fields': ('protocolo', 'data_ocorrencia', 'local')
        }),
        ('Detalhes da Ocorrência', {
            'fields': ('descricao', 'pessoas_envolvidas')
        }),
        ('Administrativo', {
            'fields': ('policial_responsavel',)
        }),
    )
