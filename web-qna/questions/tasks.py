from django.conf import settings
from django.core.mail import send_mail
from celery import shared_task
from .centrifugo import publish_to_centrifugo
from .context_processors import refresh_popular_tags_cache


@shared_task
def send_new_answer_email_task(recipient_email, question_title, question_url, answer_text):
    if not recipient_email:
        return
    subject = f"Новый ответ на ваш вопрос: {question_title}"
    message = (
        f"Здравствуйте!\n\n"
        f"На ваш вопрос «{question_title}» появился новый ответ:\n"
        f"{answer_text}\n\n"
        f"Перейти к вопросу: {question_url}"
    )
    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[recipient_email],
        fail_silently=False,
    )


@shared_task
def send_answer_to_centrifugo_task(channel, data):
    publish_to_centrifugo(channel, data)


@shared_task
def update_popular_tags_task():
    refresh_popular_tags_cache()