from django.db import models
from django.contrib.auth.models import User
import uuid


class Certificate(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    student_name = models.CharField(
        max_length=100
    )

    course_name = models.CharField(
        max_length=100
    )

    issued_date = models.DateField()

    certificate_file = models.FileField(
        upload_to='certificates/'
    )

    unique_id = models.UUIDField(
        default=uuid.uuid4,
        editable=False
    )

    qr_code = models.ImageField(
        upload_to='qr_codes/',
        blank=True
    )

    def __str__(self):
        return self.student_name

# Create your models here.
