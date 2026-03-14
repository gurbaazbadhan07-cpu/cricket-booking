from django.db import models


class Ground(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)

    price_weekday_morning = models.IntegerField()
    price_weekday_day = models.IntegerField()
    price_weekday_evening = models.IntegerField()

    price_weekend_morning = models.IntegerField()
    price_weekend_day = models.IntegerField()
    price_weekend_evening = models.IntegerField()

    def __str__(self):
        return self.name


class Booking(models.Model):
    ground = models.ForeignKey(Ground, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    date = models.DateField()
    slot = models.CharField(max_length=20)
    advance_paid = models.BooleanField(default=False)
    status = models.CharField(
    max_length=20,
    default="Pending"
)

    def __str__(self):
        return f"{self.name} - {self.slot} - {self.date}"