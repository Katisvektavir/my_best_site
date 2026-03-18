from django.http import HttpResponse


def index(request):
    response = HttpResponse(str(request.headers), content_type='text/plain')
    return response
