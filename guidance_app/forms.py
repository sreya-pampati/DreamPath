from django import forms
from .models import Skill, UserSubmission
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = '__all__' 

class UserSubmissionForm(forms.ModelForm):
    class Meta:
        model = UserSubmission
        fields = '__all__'

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super(CustomUserCreationForm, self).save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if username and not username.isalnum():
            raise ValidationError('Username must be alphanumeric.')
        return username