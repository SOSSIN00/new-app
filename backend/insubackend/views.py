from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
from .models import EmailForm
from .serializers import EmailFormSerializer
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.

class sendEmail(APIView):
    def post(self, request):
        serializer = EmailFormSerializer(data=request.data)
        if serializer.is_valid():
            # Save form data to the database
            saved_form = serializer.save()

            # Extract form data
            name = saved_form.name
            email = saved_form.email
            number = saved_form.number
            insurance_product = saved_form.insurance_product

            recipient_email = "seannganga3@gmail.com"

            # Email subject and body
            subject = f"New Insurance Quote Request from {name}"
            message = (
                f"A new insurance quote request has been submitted.\n\n"
                f"**Details:**\n"
                f"Name: {name}\n"
                f"Email: {email}\n"
                f"Phone Number: {number}\n"
                f"Product Selected: {insurance_product}\n\n"
                "Please follow up with the client as soon as possible."
            )

            try:
                # Send email
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,  # Sender (must be configured)
                    [recipient_email],
                    fail_silently=False,
                )
            except Exception as e:
                return Response(
                    {"error": f"Data saved, but email failed to send: {str(e)}"},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )
            # Return success response
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
