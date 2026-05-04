from django.http import HttpResponse

def home(request):
    return HttpResponse("<H1>Hello Word!</H1>")
