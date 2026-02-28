from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=255)
    birth_date = models.DateField(default=0)
    phone_number = models.CharField(default=0, null=True, blank=True)
    email = models.EmailField(max_length=255)
    kurs = models.SmallIntegerField(default=0)
    GPA = models.DecimalField(default=0, decimal_places=5, max_digits=5)
    activeness = models.BooleanField(default=False)
    registered_date = models.DateTimeField(default=0)


    def __str__(self):
        return f"{self.name} {self.phone_number}"



class Teacher(models.Model):
    name = models.CharField(max_length=255)
    family_name = models.CharField(max_length=255, blank=True, null=True)
    major = models.CharField(max_length=255)
    start_date = models.DateField(default=0)
    salary = models.BigIntegerField(default=0)
    phone_number = models.CharField(default=0, blank=True, null=True)
    email = models.EmailField(max_length=255, blank=True, null=True)
    experience_year = models.SmallIntegerField(default=0)


    def __str__(self):
        return f"{self.name} {self.family_name} {self.major}"



class Car(models.Model):
    marka = models.CharField(max_length=255)
    model = models.CharField(max_length=50)
    manufactured_year = models.SmallIntegerField(default=0)
    color = models.CharField(max_length=20)
    price = models.BigIntegerField()
    dostance = models.BigIntegerField()
    fuel_type = models.CharField(max_length=50)
    is_selling = models.BooleanField(default=False) 

    def __str__(self):
        return f"{self.marka} {self.model}"





class Employee(models.Model):
    full_name = models.CharField(max_length=200)
    position = models.CharField(max_length=100)
    hire_date = models.DateField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    passport_number = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.full_name}"



class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    manufacturer = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name}"





class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author_name = models.CharField(max_length=150)
    published_date = models.DateTimeField()
    views = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    slug = models.SlugField()
    image = models.ImageField(upload_to='news/')

    def __str__(self):
        return f"{self.title}"




class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_months = models.IntegerField()
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)
    student_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name}"




class Order(models.Model):
    order_number = models.CharField(max_length=50)
    customer_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    delivered_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.order_number}"
    



class Blog(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    views = models.IntegerField(default=0)
    likes = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title}"
    


class Patient(models.Model):
    name = models.CharField(max_length=200)
    birth_date = models.DateField()
    blood_group = models.CharField(max_length=5)
    diagnosis = models.TextField()
    admitted_date = models.DateTimeField()
    discharge_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name}"
    

