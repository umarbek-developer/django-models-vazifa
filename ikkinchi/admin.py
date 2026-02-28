from django.contrib import admin

# Register your models here.

from .models import LibraryMember, Event, Payment, Movie, RestaurantMenuItem, \
Delivery, Complaint,InventoryItem, FitnessProgress, SupportTicket

admin.site.register(LibraryMember)
admin.site.register(Event)
admin.site.register(Payment)
admin.site.register(Movie)
admin.site.register(RestaurantMenuItem)
admin.site.register(Delivery)
admin.site.register(Complaint)
admin.site.register(InventoryItem)
admin.site.register(FitnessProgress)
admin.site.register(SupportTicket)



