from django.core.cache import cache
from .models import Tag

POPULAR_TAGS_CACHE_KEY = "popular_tags_v1"
SIDEBAR_CACHE_TTL = 60 * 15  # 15 минут


def refresh_popular_tags_cache():
    tags = list(Tag.objects.popular())
    cache.set(POPULAR_TAGS_CACHE_KEY, tags, SIDEBAR_CACHE_TTL)
    return tags
    

def sidebar_data(request):
    tags = cache.get(POPULAR_TAGS_CACHE_KEY)
    if tags is None:
        tags = refresh_popular_tags_cache()
    return {
        "popular_tags": tags,
    }

popular_tags = sidebar_data