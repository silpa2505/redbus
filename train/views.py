from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def listoftrain(request):
    return render(request,'listoftrain.html')

