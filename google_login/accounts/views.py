from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.shortcuts import redirect

@login_required
def home(request):
    return HttpResponse(
        f"""
        Welcome, {request.user.email}!<br>
        <a href="/accounts/logout/">Logout</a>
        """
    )