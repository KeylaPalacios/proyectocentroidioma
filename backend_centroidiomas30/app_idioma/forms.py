from django import forms
from .models import Idioma, Curso_Idioma, Estudiante_Idioma, Profesor_Idioma, Inscripcion_Idioma, Evaluacion_Idioma, Material_Didactico_Idioma

class IdiomaForm(forms.ModelForm):
    class Meta:
        model = Idioma
        fields = '__all__'

class Curso_IdiomaForm(forms.ModelForm):
    class Meta:
        model = Curso_Idioma
        fields = '__all__'
        widgets = {
            'fecha_inicio_oferta': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'material_incluido': forms.Textarea(attrs={'rows': 4}),
        }
        labels = {
            'id_idioma': 'Idioma',
        }

class Estudiante_IdiomaForm(forms.ModelForm):
    class Meta:
        model = Estudiante_Idioma
        fields = '__all__'
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'fecha_inscripcion': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }

class Profesor_IdiomaForm(forms.ModelForm):
    class Meta:
        model = Profesor_Idioma
        fields = '__all__'
        widgets = {
            'fecha_contratacion': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }
        labels = {
            'idioma_enseñanza': 'Idioma que enseña',
        }

class Inscripcion_IdiomaForm(forms.ModelForm):
    class Meta:
        model = Inscripcion_Idioma
        fields = '__all__'
        widgets = {
            'fecha_inscripcion': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'fecha_finalizacion': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }
        labels = {
            'id_estudiante': 'Estudiante',
            'id_curso': 'Curso',
            'id_profesor_asignado': 'Profesor Asignado',
        }

class Evaluacion_IdiomaForm(forms.ModelForm):
    class Meta:
        model = Evaluacion_Idioma
        fields = '__all__'
        widgets = {
            'fecha_evaluacion': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }
        labels = {
            'id_inscripcion': 'Inscripción',
        }

class Material_Didactico_IdiomaForm(forms.ModelForm):
    class Meta:
        model = Material_Didactico_Idioma
        fields = '__all__'
        labels = {
            'id_curso': 'Curso',
        }
