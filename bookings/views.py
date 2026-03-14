from django.shortcuts import render, redirect
from .models import Ground, Booking


def home(request):
    grounds = Ground.objects.all()
    return render(request, "home.html", {"grounds": grounds})


def book(request):

    slots = ["6am-10am", "10am-2pm", "2pm-6pm"]

    if request.method == "POST":
        name = request.POST["name"]
        phone = request.POST["phone"]
        date = request.POST["date"]
        slot = request.POST["slot"]

        exists = Booking.objects.filter(date=date, slot=slot).exists()

        if exists:
            return render(request, "book.html", {
                "slots": slots,
                "error": "This slot is already booked."
            })

        Booking.objects.create(
            ground_id=1,
            name=name,
            phone=phone,
            date=date,
            slot=slot,
            status="Pending"
        )

        return redirect("/payment/")

    return render(request, "book.html", {"slots": slots})


def payment(request):
    return render(request, "payment.html")