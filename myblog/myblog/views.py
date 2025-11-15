from django.http import HttpResponse
def myblog(request):
    return HttpResponse("This is my blog")