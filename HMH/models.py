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
    ROOM_TYPES = [
        ("single", "Single"),
        ("double", "Double"),
        ("suite", "Suite"),
    ]

    room_num = models.IntegerField()
    room_type = models.CharField(max_length=20, choices=ROOM_TYPES)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2,default="2000")
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'HMH_Room'


# Reservation Table
class Reservation(models.Model):
    guest_name = models.CharField(max_length=100,default=" ")
    room = models.ForeignKey(Room, on_delete=models.CASCADE)

    check_in_date = models.DateField(null=True, blank=True)
    check_out_date = models.DateField(null=True, blank=True)

    booking_time = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return self.guest_name


    class Meta:
        db_table = 'HMH_Reservation'



class Bill(models.Model):
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE)

    room_charges = models.FloatField(null=True, blank=True)
    service_charges = models.FloatField(null=True, blank=True)
    total_amount = models.FloatField(null=True, blank=True)
    total_days = models.IntegerField(null=True, blank=True)

    generated_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return f"Bill {self.id}"

    class Meta:
        db_table = 'HMH_Bill'
class CheckIn(models.Model):
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE)
    check_in_time = models.DateTimeField(auto_now_add=True,null=True)

    def __str__(self):
        return f"CheckIn: {self.reservation.guest.name}"
    class Meta:
        db_table = 'HMH_Checkin'
        
class CheckOut(models.Model):
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE)
    check_out_time = models.DateTimeField(auto_now_add=True,null=True)
    extra_charges = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"CheckOut: {self.reservation.guest.name}"
    class Meta:
        db_table = 'HMH_Checkout'