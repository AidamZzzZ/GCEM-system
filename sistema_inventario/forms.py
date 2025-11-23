from django import forms
from .models import Departamento, Objeto


class DepartamentoForm(forms.ModelForm):
    class Meta:
        model = Departamento
        fields = ["nombre", "descripcion"]

class ObjetoForm(forms.ModelForm):
    class Meta:
        model = Objeto
        fields = ["nombre", "codigo"]