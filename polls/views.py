from django.http import HttpResponse


def index(request):
    """Return a plain text response for the polls index page."""
    return HttpResponse("Hello, world. You're at the polls index.")
