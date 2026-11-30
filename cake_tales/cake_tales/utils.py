from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings

def send_email(recipient,subject,template,context):
    mail = EmailMultiAlternatives(from_email=settings.EMAIL_HOST_USER,to=[recipient],subject=subject)
    content = render_to_string(template,context=context)
    mail.attach_alternative(content,mimetype='text/html')
    mail.send()