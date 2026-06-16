from django.shortcuts import (
    render,
    redirect
)

from django.contrib.auth.forms import (
    UserCreationForm
)

from django.contrib.auth import login

from django.contrib.auth.decorators import (
    login_required
)

from .forms import CertificateForm
from .models import Certificate

import qrcode
from io import BytesIO
from django.core.files.base import ContentFile


# Register Page
def register(request):

    form = UserCreationForm()

    if request.method == 'POST':

        form = UserCreationForm(
            request.POST
        )

        if form.is_valid():

            user = form.save()

            login(
                request,
                user
            )

            return redirect(
                'dashboard'
            )

    context = {
        'form': form
    }

    return render(
        request,
        'register.html',
        context
    )


# Dashboard
@login_required
def dashboard(request):

    certificates = Certificate.objects.filter(
        user=request.user
    )

    context = {
        'certificates': certificates
    }

    return render(
        request,
        'dashboard.html',
        context
    )


# Upload Certificate
@login_required
def upload_certificate(request):

    form = CertificateForm()

    if request.method == 'POST':

        form = CertificateForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            certificate = form.save(
                commit=False
            )

            certificate.user = request.user
            certificate.save()

            qr = qrcode.make(
                str(
                    certificate.unique_id
                )
            )

            buffer = BytesIO()

            qr.save(buffer)

            filename = f'{certificate.unique_id}.png'

            certificate.qr_code.save(
                filename,
                ContentFile(
                    buffer.getvalue()
                ),
                save=True
            )

            return redirect(
                'dashboard'
            )

    context = {
        'form': form
    }

    return render(
        request,
        'upload_certificate.html',
        context
    )


# Verify Certificate
def verify_certificate(request):

    result = None

    if request.method == 'POST':

        uid = request.POST.get(
            'unique_id'
        )

        try:

            result = Certificate.objects.get(
                unique_id=uid
            )

        except:

            result = "fake"

    context = {
        'result': result
    }

    return render(
        request,
        'verify_certificate.html',
        context
    )
# Create your views here.
