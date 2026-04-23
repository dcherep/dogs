from django.shortcuts import render
from django.http import HttpResponseRedirect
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

def breed_list(request):
    breeds=Breed.objects.all()
    dogs=Dog.objects.all()
    return render(request, 'breed_list.html',{'breeds':breeds,'dog':dogs})
def photos(request):
    breeds = Breed.objects.all()
    dogs = Dog.objects.all()
    return render(request, 'photos.html',{'breeds': breeds, 'dogs': dogs})

def about(request):
    breeds=Breed.objects.all()
    return render(request, 'about.html',{'breeds':breeds})


def formAddBreed(request):
    breeds=Breed.objects.all()
    return render(request, 'addBreed.html',{'breeds':breeds})

def addBreed(request):
    name=request.POST.get("title")
    newBreed=Breed()
    newBreed.title=name
    newBreed.save()
    return HttpResponseRedirect("/addbreedform")

def formAddDog(request):
    breeds=Breed.objects.all()
    return render(request, 'addDog.html',{'breeds':breeds})

def addDog(request):
    name=request.POST.get("name")
    age=request.POST.get("age")
    weight=request.POST.get("weight")
    description = request.POST.get("desc")
    breed_id = request.POST.get("breed")

    breed = Breed.objects.get(id=breed_id)

    dog = Dog()
    dog.name = name
    dog.age = age
    dog.weight = weight
    dog.description = description
    dog.breed = breed

    dog.save()
    return HttpResponseRedirect("/adddogform")