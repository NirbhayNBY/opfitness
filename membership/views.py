from django.shortcuts import render
from .models import Membership

def membership_list(request):
    plans = Membership.objects.all()
    return render(request, 'membership.html', {'plans': plans})
