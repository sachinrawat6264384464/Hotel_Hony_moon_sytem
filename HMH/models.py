from django.db import models

# Guest Table
class Guest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.IntegerField(null=True, blank=True)
    address = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'HMH_Guest'


# Room Table
class Room(models.Model):
    room_num = models.IntegerField()
    room_type = models.CharField(max_length=20)
    is_smoking = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)
    price = models.IntegerField()

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'HMH_Room'


# Reservation Table
class Reservation(models.Model):
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE, null=True, blank=True)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    phone = models.IntegerField(null=True, blank=True)
    checkin_date = models.DateField()
    checkout_date = models.DateField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'HMH_Reservation'


# Bill Table
class Bill(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, null=True, blank=True)
    room_charges = models.IntegerField()
    tax = models.FloatField()
    total_amount = models.IntegerField()

    def __str__(self):
        return f"Bill {self.id}"

    class Meta:
        db_table = 'HMH_Bill'
