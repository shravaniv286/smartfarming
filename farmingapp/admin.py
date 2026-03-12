from django.contrib import admin

from django.contrib import admin
from .models import Farmer, Crop, Weather, MarketPrice

admin.site.register(Farmer)
admin.site.register(Crop)
admin.site.register(Weather)
admin.site.register(MarketPrice)