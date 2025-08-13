from django.db import models

class BoletimDeOcorrencia(models.Model):
    """
    Representa um Boletim de Ocorrência no sistema.
    """
    protocolo = models.CharField(max_length=50, unique=True, verbose_name="Nº do Protocolo")
    data_ocorrencia = models.DateTimeField(verbose_name="Data e Hora da Ocorrência")
    local = models.CharField(max_length=255, verbose_name="Local do Fato")
    descricao = models.TextField(verbose_name="Descrição do Fato")
    pessoas_envolvidas = models.TextField(
        verbose_name="Pessoas Envolvidas",
        help_text="Liste as pessoas envolvidas, separando por vírgulas ou quebras de linha."
    )
    policial_responsavel = models.CharField(max_length=100, verbose_name="Policial Responsável")
    data_registro = models.DateTimeField(auto_now_add=True, verbose_name="Data do Registro")

    def __str__(self):
        return f"BO nº {self.protocolo} - {self.local}"

    class Meta:
        verbose_name = "Boletim de Ocorrência"
        verbose_name_plural = "Boletins de Ocorrência"
        ordering = ['-data_ocorrencia']
