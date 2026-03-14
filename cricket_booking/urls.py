from django.contrib import admin
from django.urls import path
from bookings.views import home, book, payment

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('book/', book),
    path('payment/', payment),
]

