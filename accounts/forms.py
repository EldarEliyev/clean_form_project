from django import forms 
from.models import UserProfile


class RegistrationForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput(),  label="Parolun tekrari")

    class Meta:
        model = UserProfile
        fields = ["username",  "email",  "password"]

        widgets = {
            "password":  forms.PasswordInput(),
        }

    def clean_username(self):
        username = self.cleaned_data.get("username")

        if username.lower() == "admin":
            raise forms.ValidationError("Istifadeci adi admin ola bilmez")
        
        return username


    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")


        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError("Daxil edilen parollar bir biri ile eyni deyil!")
            
            return cleaned_data