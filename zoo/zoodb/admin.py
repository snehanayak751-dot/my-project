from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import animals
from .models import donar
from .models import caretaker


# Register your models here.

admin.site.register(animals)
admin.site.register(donar)
admin.site.register(caretaker)
