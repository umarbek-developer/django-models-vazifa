from django.db import models
from django.utils import timezone

# Create your models here.

class LibraryMember(models.Model):
    member_id = models.IntegerField(unique=True)
    full_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=50, blank=False, null=False)
    email = models.EmailField(max_length=255, blank=True, null=True)
    address = models.CharField(max_length=255, blank=False, null=False)
    memberance_start_date = models.DateField(default=0)
    memberance_end_date = models.DateField(default=0)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.full_name} {self.phone_number}"




class Event(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    holding_address = models.CharField(max_length=100)
    date_time = models.DateTimeField(default=timezone.now)
    end_time = models.TimeField(default=0)
    ticket_price = models.PositiveBigIntegerField()
    participants_limit = models.SmallIntegerField()
    is_active = models.BooleanField(default=False) 


    def __str__(self):
        return f"{self.name} {self.date_time}"



class Payment(models.Model):
    CURRENCY_CHOICES = [
        ('USD', 'US Dollar'),
        ('EUR', 'Euro'),
        ('UZS', 'Uzbek So\'m'),
    ]


    PAYMENT_CHOICES = [
        ('KARTA', 'KARTA'),
        ('NAQD', 'NAQD'),
        ('TRANSFER', 'TRANSFER'),
    ]


    STATUS_CHOICES = [
        ('ACTIVE', 'ACTIVE'),
        ('PASSIVE', 'PASSIVE'),
        ('NOTACTIVE', 'NOTACTIVE'),
    ]

    transaction_number = models.SmallIntegerField(unique=True)
    payer_name = models.CharField(max_length=50)
    price = models.BigIntegerField()


    currency = models.CharField(
        max_length=3,
        choices=CURRENCY_CHOICES,
        default='USD'
    )

    payment_type = models.CharField(
        max_length=10,
        choices=PAYMENT_CHOICES,
        default='NAQD'
    )

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )


    payment_date = models.DateField(timezone.now)
    description = models.TextField()

    def __str__(self):
        return f"{self.transaction_number} {self.payer_name}"





class Movie(models.Model):

    GENRE_CHOICES = [
        ('ACTION', 'Action'),
        ('COMEDY', 'Comedy'),
        ('DRAMA', 'Drama'),
        ('HORROR', 'Horror'),
    ]

    AGE_CHOICES = [
        ('0+', '0+'),
        ('12+', '12+'),
        ('18+', '18+'),
    ]

    name = models.CharField(max_length=200)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES)
    duration_minutes = models.IntegerField()
    release_year = models.IntegerField()
    director = models.CharField(max_length=150)
    rating = models.FloatField()
    age_limit = models.CharField(max_length=5, choices=AGE_CHOICES)
    description = models.TextField()

    def __str__(self):
        return f"{self.name}"


class RestaurantMenuItem(models.Model):

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    calories = models.IntegerField()
    spice_level = models.IntegerField()
    is_available = models.BooleanField(default=True)
    preparation_time = models.IntegerField()

    def __str__(self):
        return f"{self.name}"







class Delivery(models.Model):

    TYPE_CHOICES = [
        ('STANDARD', 'Standart'),
        ('FAST', 'Tezkor'),
    ]

    STATUS_CHOICES = [
        ('NEW', 'Yangi'),
        ('ON_THE_WAY', 'Yulda'),
        ('DELIVERED', 'Yetdi'),
        ('CANCELLED', 'Bekor'),
    ]

    delivery_number = models.CharField(max_length=50, unique=True)
    receiver_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    delivery_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='NEW')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.delivery_number}"




class Complaint(models.Model):

    PRIORITY_CHOICES = [
        ('LOW', 'Past'),
        ('MEDIUM', 'O‘rta'),
        ('HIGH', 'Yuqori'),
    ]

    STATUS_CHOICES = [
        ('OPEN', 'Ochiq'),
        ('IN_PROGRESS', 'Ko‘rib chiqilmoqda'),
        ('CLOSED', 'Yopildi'),
    ]

    complaint_number = models.CharField(max_length=50, unique=True)
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='LOW')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.complaint_number}"
    


class InventoryItem(models.Model):

    sku = models.CharField(max_length=50, unique=True)
    product_name = models.CharField(max_length=200)
    description = models.TextField()
    quantity = models.IntegerField()
    minimum_limit = models.IntegerField()
    arrival_date = models.DateField()
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.product_name}"
    

class FitnessProgress(models.Model):

    name = models.CharField(max_length=150)
    date = models.DateField()
    weight = models.FloatField()
    height = models.IntegerField()
    steps = models.IntegerField()
    workout_duration = models.IntegerField()
    water_intake = models.FloatField()
    note = models.TextField()

    def __str__(self):
        return f"{self.name}"
    


class SupportTicket(models.Model):

    CATEGORY_CHOICES = [
        ('LOGIN', 'Login'),
        ('PAYMENT', 'To‘lov'),
        ('ERROR', 'Xatolik'),
        ('OTHER', 'Boshqa'),
    ]

    STATUS_CHOICES = [
        ('OPEN', 'Open'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
        ('CLOSED', 'Closed'),
    ]

    ticket_number = models.CharField(max_length=50, unique=True)
    username = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ticket_number}"


