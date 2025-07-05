from django.shortcuts import render, redirect
from .forms import RegisterForm
from register import views as v
from .product_serializer import ProductResource
from django.http import HttpResponse
from openpyxl import Workbook
import pandas as pd

from .models import Classeur1
def register(response):
    if response.method == "POST":
        form = RegisterForm(response.POST)
        if form.is_valid():
            form.save()
           
            return redirect("/home")  # Redirige vers la page de connexion après l'inscription
    else:
        form = RegisterForm()
    
    return render(response, "register/register.html", {"form": form})


