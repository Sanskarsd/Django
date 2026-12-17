from django.shortcuts import render
from django.http import HttpResponse

def home(request):

    if 'name' not in request.session:

        if request.method == 'POST':
            request.session['name'] = request.POST.get('name')
            request.session['counter'] = 1

        else:
            return render(request,'home.html')

    else:
        request.session['counter'] += 1

    return HttpResponse(
        f"Welcome {request.session['name']}!<br>"
        f"Counter: {request.session['counter']}"
    )