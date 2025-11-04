from django.contrib import admin
from django.urls import path, include

from grades import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('grades.urls')),
]
