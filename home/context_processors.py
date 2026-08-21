from django.conf import settings


def posthog(request):
    return {
        'POSTHOG_API_KEY': settings.POSTHOG_API_KEY,
        'POSTHOG_HOST': settings.POSTHOG_HOST,
    }
