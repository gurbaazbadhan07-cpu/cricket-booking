from django.contrib import admin
from django.utils.html import format_html
from .models import Ground, Booking


class BookingAdmin(admin.ModelAdmin):

    list_display = ("name", "phone", "date", "slot", "status", "whatsapp")

    def whatsapp(self, obj):

        message = f"Hello {obj.name}, your cricket ground booking for {obj.date} ({obj.slot}) has been confirmed."

        link = f"https://wa.me/{obj.phone}?text={message}"

        return format_html('<a href="{}" target="_blank">Send WhatsApp</a>', link)


admin.site.register(Ground)
admin.site.register(Booking, BookingAdmin)