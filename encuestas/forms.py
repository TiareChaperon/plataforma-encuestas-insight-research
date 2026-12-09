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

        labels = {
            "titulo": "Título",
            "descripcion": "Descripción",
            "modalidad": "Modalidad",
            "fecha_inicio": "Fecha de inicio",
            "fecha_termino": "Fecha de término",
            "grupos_permitidos": "Grupos permitidos",
            "activa": "Encuesta activa",
        }

        widgets = {
            "titulo": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Encuesta de satisfacción 2026",
                }
            ),

            "descripcion": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": (
                        "Describe brevemente el objetivo "
                        "de la encuesta"
                    ),
                }
            ),

            "modalidad": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "fecha_inicio": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),

            "fecha_termino": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "type": "date",
                    "class": "form-control",
                }
            ),

            "grupos_permitidos": forms.CheckboxSelectMultiple(),

            "activa": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        opciones_modalidad = list(
            self.fields["modalidad"].choices
        )

        if (
            opciones_modalidad
            and opciones_modalidad[0][0] == ""
        ):
            opciones_modalidad[0] = (
                "",
                "Selecciona una modalidad",
            )

        self.fields[
            "modalidad"
        ].choices = opciones_modalidad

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

        labels = {
            "nombre": "Nombre del grupo",
            "descripcion": "Descripción",
            "participantes": "Participantes",
        }

        widgets = {
            "nombre": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Clientes Temuco",
                }
            ),

            "descripcion": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": (
                        "Describe el grupo de participantes"
                    ),
                }
            ),

            "participantes":
                forms.CheckboxSelectMultiple(),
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

        labels = {
            "enunciado": "Pregunta",
            "tipo": "Tipo de pregunta",
            "obligatoria": "Pregunta obligatoria",
            "orden": "Orden",
        }

        widgets = {
            "enunciado": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Escribe la pregunta",
                }
            ),

            "tipo": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "obligatoria": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),

            "orden": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "1",
                }
            ),
        }


class OpcionForm(forms.ModelForm):

    class Meta:
        model = Opcion

        fields = [
            "texto",
        ]

        labels = {
            "texto": "Texto de la opción",
        }

        widgets = {
            "texto": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Ej: Excelente",
                }
            ),
        }
