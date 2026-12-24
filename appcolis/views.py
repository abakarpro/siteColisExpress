# from django.http import HttpResponse
import random

from django.http import HttpResponse
from django.shortcuts import render

from .forms import RegisterParcelForm
from .models import Parcel


# Liste colis
# colis_data = ["Colis 1", "Colis 2", "Colis 3", "Colis 4", "Colis 5"]
colis_data = Parcel.objects.all()
# Create your views here.
def home_page(request):
    nom_entrepot="Abakar Pro Center"
    nb_colis = len(Parcel.objects.all())  
    context = {'nom_entrepot': nom_entrepot, 
               'nb_colis': nb_colis}
    return render(request, 'index.html', context=context)


def parcels_page(request):
    return render(request, "parcels.html", context={"colis": colis_data})

def add_parcel_page(request):

    if request.method == 'POST':
        form = RegisterParcelForm(request.POST)
        if form.is_valid():
            form.save() # Insertion dans la BD
            return HttpResponse(" <p>Enregistrement effectué avec success </p>" \
            "<p> <a href='/'>Accueil </a> </p>")       
    else:
        form = RegisterParcelForm()
        return render(request, "add_parcel.html", context={ 'form': form})


def tracking_page(request):
    parcel = None
    error = None
    if request.method == 'POST': 
        tracking_number = request.POST.get('tracking_number')  
        try: 
            parcel = Parcel.objects.get(tracking_number=tracking_number) 
        except Parcel.DoesNotExist:
             error = "Aucun colis n'existe ave ce N° de suivi"
                              
    return render(request, "tracking.html", {"parcel": parcel, "error": error})   
        
              