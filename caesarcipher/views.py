from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .utils import caesardecrypt,caesarencrypt

# Create your views here.

def fun(request):
    template = loader.get_template("caesarcipher/home.html")
    return HttpResponse(template.render())



def cipher(request):
    en=None
    template = loader.get_template("caesarcipher/encrypt.html")
    
    if request.method =='POST':
       
        text = request.POST.get("text")
        key = int(request.POST.get("key",0))
        action = request.POST.get("action")
    
        if action=="encrypt":
            en = caesarencrypt(text,key)
        elif action=="decrypt":
            en = caesardecrypt(text,key)

    
    context={
        "encrypted" : en
    }
    
    return render(request,"caesarcipher/encrypt.html", context)