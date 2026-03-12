from django.db import models

class Farmer(models.Model):
    name = models.CharField(max_length=100)
    village = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)

    def __str__(self):
        return self.name


class Crop(models.Model):
    crop_name = models.CharField(max_length=100)
    season = models.CharField(max_length=50)
    soil_type = models.CharField(max_length=100)

    def __str__(self):
        return self.crop_name


class Weather(models.Model):
    location = models.CharField(max_length=100)
    temperature = models.IntegerField()
    humidity = models.IntegerField()

    def __str__(self):
        return self.location


class MarketPrice(models.Model):
    crop = models.ForeignKey(Crop, on_delete=models.CASCADE)
    price = models.IntegerField()
    market_name = models.CharField(max_length=100)

    def __str__(self):
        return self.market_name
