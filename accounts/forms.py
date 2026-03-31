from django import forms
from .models import StudentRecord


class StudentRecordForm(forms.ModelForm):

    class Meta:
        model = StudentRecord
        fields = '__all__'