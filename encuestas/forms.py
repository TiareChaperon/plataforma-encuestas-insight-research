from django import forms

from .models import Encuesta


class EncuestaForm(forms.ModelForm):

    class Meta:
        model = Encuesta

        fields = [
            "titulo",
            "descripcion",
            "modalidad",
            "fecha_inicio",
            "fecha_termino",
        ]

        widgets = {
            "fecha_inicio": forms.DateInput(
                attrs={"type": "date"}
            ),
            "fecha_termino": forms.DateInput(
                attrs={"type": "date"}
            ),
        }

    def clean(self):
        datos = super().clean()

        fecha_inicio = datos.get("fecha_inicio")
        fecha_termino = datos.get("fecha_termino")

        if (
            fecha_inicio
            and fecha_termino
            and fecha_termino < fecha_inicio
        ):
            raise forms.ValidationError(
                "La fecha de término no puede ser anterior "
                "a la fecha de inicio."
            )

        return datos
