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
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
