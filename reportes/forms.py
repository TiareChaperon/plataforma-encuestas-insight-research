from django import forms

from .models import Reporte


class ReporteForm(forms.ModelForm):

    class Meta:
        model = Reporte
        fields = [
            "encuesta",
            "titulo",
            "resultados",
            "conclusiones",
            "recomendaciones",
            "estado",
        ]
        widgets = {
            "encuesta": forms.Select(
                attrs={"class": "form-select"}
            ),
            "titulo": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Informe Ejecutivo de Satisfacción 2026",
                }
            ),
            "resultados": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Resume los principales hallazgos cuantitativos y cualitativos...",
                }
            ),
            "conclusiones": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Redacta las conclusiones clave del estudio...",
                }
            ),
            "recomendaciones": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Detalla las recomendaciones accionables...",
                }
            ),
            "estado": forms.Select(
                attrs={"class": "form-select"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["estado"].choices = [
            (Reporte.Estado.BORRADOR, "Borrador"),
            (Reporte.Estado.EN_REVISION, "En revisión (enviar a Cliente)"),
        ]