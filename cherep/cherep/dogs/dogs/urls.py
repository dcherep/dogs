from django.contrib import admin
from django.urls import path
from main import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.main),
    path('dog/<int:id_dog>', views.dog_info),
    path('breed/<int:id_breed>', views.breed),
    path('breeds', views.breed_list),
    path('photos', views.photos),
    path('about', views.about),
    path('addbreed/', views.addBreed),
    path('addbreedform/', views.formAddBreed),
    path('adddogform/', views.formAddDog),
    path('adddog/', views.addDog),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
