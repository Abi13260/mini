from django import forms
from .models import Certificate


class CertificateForm(forms.ModelForm):

    class Meta:
        model = Certificate

        fields = [
            'student_name',
            'course_name',
            'issued_date',
            'certificate_file'
        ]