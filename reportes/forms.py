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


class RevisionReporteForm(forms.Form):

    ACCIONES = [
        ("APROBAR", "Aprobar reporte ejecutivo"),
        ("OBSERVAR", "Solicitar correcciones (devolver a Borrador)"),
    ]

    accion = forms.ChoiceField(
        choices=ACCIONES,
        widget=forms.Select(attrs={"class": "form-select"}),
        label="Decisión de revisión",
    )

    observaciones_cliente = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Indica observaciones o ajustes requeridos (obligatorio si solicitas correcciones)...",
            }
        ),
        label="Observaciones para el analista",
    )

    def clean(self):
        cleaned_data = super().clean()
        accion = cleaned_data.get("accion")
        observaciones = (cleaned_data.get("observaciones_cliente") or "").strip()

        if accion == "OBSERVAR" and not observaciones:
            self.add_error(
                "observaciones_cliente",
                "Debes ingresar observaciones si devuelves el reporte para corrección.",
            )

        return cleaned_data