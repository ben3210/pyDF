from django import forms

class UploadFileForm(forms.Form):
    title = forms.CharField(max_length=50)
    author = forms.CharField(max_length=50)
    files = forms.FileField(required=True)