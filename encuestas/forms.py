from django import forms

from usuarios.models import Usuario

from .models import (
    Encuesta,
    GrupoParticipantes,
    Opcion,
    Pregunta,
)


class EncuestaForm(forms.ModelForm):

    class Meta:
        model = Encuesta

        fields = [
            "titulo",
            "descripcion",
            "modalidad",
            "fecha_inicio",
            "fecha_termino",
            "grupos_permitidos",
            "activa",
        ]

        widgets = {
            "fecha_inicio": forms.DateInput(
                attrs={"type": "date"}
            ),

            "fecha_termino": forms.DateInput(
                attrs={"type": "date"}
            ),

            "grupos_permitidos":
                forms.CheckboxSelectMultiple(),
        }

    def clean(self):
        datos = super().clean()

        fecha_inicio = datos.get(
            "fecha_inicio"
        )

        fecha_termino = datos.get(
            "fecha_termino"
        )

        if (
            fecha_inicio
            and fecha_termino
            and fecha_termino < fecha_inicio
        ):
            raise forms.ValidationError(
                "La fecha de término no puede ser "
                "anterior a la fecha de inicio."
            )

        return datos


class GrupoParticipantesForm(forms.ModelForm):

    class Meta:
        model = GrupoParticipantes

        fields = [
            "nombre",
            "descripcion",
            "participantes",
        ]

        widgets = {
            "participantes":
                forms.CheckboxSelectMultiple()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields[
            "participantes"
        ].queryset = Usuario.objects.filter(
            rol=Usuario.Rol.ENCUESTADO
        )


class PreguntaForm(forms.ModelForm):

    class Meta:
        model = Pregunta

        fields = [
            "enunciado",
            "tipo",
            "obligatoria",
            "orden",
        ]


class OpcionForm(forms.ModelForm):

    class Meta:
        model = Opcion

        fields = [
            "texto",
        ]
