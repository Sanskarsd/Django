from django.shortcuts import render
from django.http import HttpResponse
from django.template.response import TemplateResponse

# Create your views here.

def hello(request):
    return HttpResponse("<h1> Hello </h1>")

def welcome(request):
    return HttpResponse("<h1> Welcome </h1>")

def error_view(request):
    raise ValueError("Something went wrong!")


def home(request):

    context = {
        'name': 'Sanskar',
        'message': 'Learning Django Middleware'
    }

    return TemplateResponse(
        request,
        'home.html',
        context
    )