from celery import shared_task
from .centrifugo import publish_to_centrifugo
from .context_processors import refresh_popular_tags_cache


@shared_task
def send_answer_to_centrifugo_task(channel, data):
    publish_to_centrifugo(channel, data)

    
@shared_task
def update_popular_tags_task():
    refresh_popular_tags_cache()