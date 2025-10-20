import re
from django import forms
from django.contrib.auth.models import User
from .models import Textbook

CONCORDIA_ID_RE = re.compile(r'^\d{8}$')

class ConcordiaSignupForm(forms.Form):
    concordia_id = forms.CharField(
        label="Concordia ID",
        help_text="8-digit student ID (e.g., 40257685)",
        max_length=8
    )
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput)

    def clean_concordia_id(self):
        cid = (self.cleaned_data.get('concordia_id') or '').strip()
        if not CONCORDIA_ID_RE.match(cid):
            raise forms.ValidationError("Concordia ID must be exactly 8 digits.")
        if User.objects.filter(username=cid).exists():
            raise forms.ValidationError("An account with this Concordia ID already exists.")
        return cid

    def clean(self):
        cleaned = super().clean()
        p1, p2 = cleaned.get('password1'), cleaned.get('password2')
        if p1 and p2 and p1 != p2:
            self.add_error('password2', "Passwords do not match.")
        return cleaned

    def create_user(self):
        cid = self.cleaned_data['concordia_id']
        pwd = self.cleaned_data['password1']
        return User.objects.create_user(username=cid, password=pwd)

class TextbookForm(forms.ModelForm):
    class Meta:
        model = Textbook
        fields = ['title', 'author', 'edition', 'year', 'course_code', 'condition', 'availability']

from django import forms
from .models import Need

class NeedForm(forms.ModelForm):
    class Meta:
        model = Need
        fields = ['course_code', 'preferred_condition']
        widgets = {
            'course_code': forms.TextInput(attrs={'placeholder': 'e.g., COMP346'}),
        }
