from django import forms
from .models import Document,Profile

class DocumentForm(forms.ModelForm):

    class Meta:
        model = Document
        fields = ['title', 'file']

class ProfileForm(forms.ModelForm):

    class Meta:
        model = Profile

        fields = ['profile_image']