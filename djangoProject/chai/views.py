from django.shortcuts import render
from .models import ChaiVariety


# Create your views here.
def all_chai(request):
    chai_images = ChaiVariety.objects.all()
    return render(request, 'chai/all_chai.html')