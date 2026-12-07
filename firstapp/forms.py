from django import forms
from .models import relation
class relation_form(forms.ModelForm):
    class Meta:
        model=relation
        fields=['name','age','work','relation']
