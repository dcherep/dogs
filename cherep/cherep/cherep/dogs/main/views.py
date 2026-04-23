from django.shortcuts import render
from .models import Breed, Dog

def main(request):
    breeds=Breed.objects.all()
    dogs=Dog.objects.all()
    return render(request, 'index.html',{'breeds':breeds,'dogs':dogs})

def dog_info(request, id_dog):
    breeds=Breed.objects.all()
    dog=Dog.objects.get(id=id_dog)
    return render(request, 'info.html',{'breeds':breeds,'dog':dog})

def breed(request, id_breed):
    breeds=Breed.objects.all()
    dogs=Dog.objects.filter(breed_id=id_breed)
    return render(request, 'index.html',{'breeds':breeds,'dogs':dogs})
