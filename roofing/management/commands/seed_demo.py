"""
Seed demo data for the SS India Roofing project.

Place this file at:
    roofing/management/commands/seed_demo.py
(and make sure roofing/management/__init__.py and
 roofing/management/commands/__init__.py exist, both can be empty)

Usage:
    python manage.py seed_demo            # add demo data (safe to re-run)
    python manage.py seed_demo --reset    # delete existing data first

Image fields on Product / Service are URLs, so placeholder images are used.
Replace them with real image URLs later from the Edit pages.
"""
import random
from datetime import date, time, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction

from roofing.models import Appointment, Enquiry, Product, Service


def img(text, color="2053a3"):
    return f"https://placehold.co/600x400/{color}/ffffff?text={text.replace(' ', '+')}"


PRODUCTS = [
    ("Premium Profile Sheet",
     "Durable colour-coated profile sheets with a corrugated finish. Rust-resistant, "
     "UV-stable and ideal for factories, warehouses and homes.",
     "profile-sheet", True),
    ("Trapezoidal Profile Sheet",
     "High-strength trapezoidal profile with deep ribs for long spans and heavy rain "
     "regions. Available in 0.35 to 0.60 mm thickness.",
     "profile-sheet", True),
    ("Liner Sheet",
     "Sleek linear sheets with a modern look. Easy to install and perfect for wall "
     "cladding and false ceilings.",
     "linear-sheet", True),
    ("Aluminium Liner Sheet",
     "Lightweight, corrosion-free linear sheets in aluminium. Great for coastal areas.",
     "linear-sheet", True),
    ("Clear Polycarbonate Sheet",
     "Crystal-clear multiwall polycarbonate with UV protection. Lets in natural light "
     "while blocking harmful rays.",
     "polycarbonate-sheet", True),
    ("Tinted Polycarbonate Sheet",
     "Bronze-tinted polycarbonate for skylights, car parking and patios. Reduces glare "
     "and heat.",
     "polycarbonate-sheet", True),
    ("Economy Profile Sheet (Discontinued)",
     "Older budget profile sheet, no longer in production. Kept for record purposes.",
     "profile-sheet", False),
]

SERVICES = [
    ("Roof Installation", "installation",
     "Complete roof installation by trained crews, from measurement and framing to "
     "sheet fixing and finishing. Includes a 1-year workmanship warranty.",
     Decimal("10000.00"), True),
    ("Shed & Warehouse Roofing", "installation",
     "Large-span roofing for industrial sheds, warehouses and factories with "
     "structural support and turnkey delivery.",
     Decimal("45000.00"), True),
    ("Leak Repair", "repair",
     "Fast diagnosis and repair of roof leaks, damaged sheets and failed sealants.",
     Decimal("2500.00"), True),
    ("Sheet Replacement", "repair",
     "Replacement of cracked, rusted or storm-damaged roofing sheets with matching "
     "new sheets.",
     Decimal("6000.00"), True),
    ("Annual Roof Maintenance", "maintenance",
     "Yearly cleaning, fastener tightening, rust treatment and gutter clearing to "
     "extend your roof's life.",
     Decimal("3500.00"), True),
    ("Roof Inspection", "inspection",
     "Detailed on-site inspection with a photo report covering leaks, corrosion, "
     "structural issues and repair estimate.",
     Decimal("1000.00"), True),
    ("Free Roofing Consultation", "consultation",
     "Talk to our experts about material choice, thickness, colour and budget. "
     "No obligation.",
     None, True),
    ("Skylight Fitting (Coming Soon)", "installation",
     "Polycarbonate skylight installation. Service launching soon.",
     Decimal("8000.00"), False),
]

FIRST_NAMES = ["Arun", "Karthik", "Priya", "Meena", "Suresh", "Lakshmi", "Vignesh",
               "Divya", "Ramesh", "Anitha", "Mohan", "Deepa"]
LAST_NAMES = ["Kumar", "Raj", "Subramanian", "Pandian", "Natarajan", "Devi",
              "Murugan", "Selvam", "Krishnan", "Iyer", "Balaji", "Sundaram"]
CITIES = ["Madurai", "Dindigul", "Theni", "Tirunelveli", "Sivakasi", "Virudhunagar",
          "Trichy", "Coimbatore"]
APPT_MESSAGES = [
    "Need roofing for a new 2000 sq ft factory shed.",
    "Roof is leaking near the corner during heavy rain, please inspect.",
    "Want a quotation for polycarbonate skylight over our courtyard.",
    "Looking to replace old asbestos sheets with profile sheets.",
    "Please call before visiting. Site is near the main bus stand.",
    "",
]
APPT_SERVICE_KEYS = ["profile-sheet", "linear-sheet", "polycarbonate-sheet",
                     "installation", "repair", "inspection"]

ENQUIRIES = [
    ("Quote for 5000 sq ft profile sheets",
     "Hello, we are building a warehouse in Madurai. Please share per sq ft rates "
     "and delivery time for 0.45 mm colour-coated profile sheets."),
    ("Polycarbonate sheet thickness",
     "Which thickness do you recommend for a car parking shed? Also, what is the "
     "warranty against yellowing?"),
    ("Do you deliver outside Madurai?",
     "We are in Tirunelveli. Do you supply and install there, and is transport "
     "included in the price?"),
    ("Available colours",
     "Can you share the colour options for liner sheets? We need a grey or "
     "off-white finish."),
    ("Bulk order discount",
     "We are a contractor and need regular supply. Do you offer discounts on bulk "
     "orders?"),
    ("Payment terms",
     "Is advance payment mandatory? Can we pay in two instalments?"),
    ("Earn money fast!!!",
     "Click this link to win a free prize. (This is a spam message used as demo data.)"),
    ("Thank you",
     "Your team fixed our leak last week. Great work, just wanted to say thanks!"),
]


class Command(BaseCommand):
    help = "Populate the database with demo Products, Services, Appointments and Enquiries."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reset", action="store_true",
            help="Delete all existing Products, Services, Appointments and Enquiries first.",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        random.seed(42)  # same demo data every run

        if options["reset"]:
            Appointment.objects.all().delete()
            Enquiry.objects.all().delete()
            Service.objects.all().delete()
            Product.objects.all().delete()
            self.stdout.write(self.style.WARNING("Existing data deleted."))

        # Products
        for name, desc, ptype, active in PRODUCTS:
            Product.objects.get_or_create(
                name=name,
                defaults=dict(description=desc, product_type=ptype,
                              image=img(name), is_active=active),
            )

        # Services
        for name, stype, desc, price, active in SERVICES:
            Service.objects.get_or_create(
                name=name,
                defaults=dict(service_type=stype, description=desc, price=price,
                              image=img(name, "e0532f"), is_active=active),
            )

        # Appointments (mix of past and upcoming, every status used)
        statuses = ["pending", "pending", "pending", "confirmed", "confirmed",
                    "completed", "completed", "cancelled"]
        today = date.today()
        created_appts = 0
        for i in range(16):
            first = FIRST_NAMES[i % len(FIRST_NAMES)]
            last = LAST_NAMES[(i * 5 + 3) % len(LAST_NAMES)]
            email = f"{first}.{last}{i}@example.com".lower()
            status = statuses[i % len(statuses)]
            offset = random.randint(-20, -1) if status in ("completed", "cancelled") \
                else random.randint(1, 25)
            _, created = Appointment.objects.get_or_create(
                email=email,
                defaults=dict(
                    first_name=first,
                    last_name=last,
                    city=random.choice(CITIES),
                    phone=f"98765{i:05d}",
                    date=today + timedelta(days=offset),
                    time=time(random.choice([9, 10, 11, 12, 14, 15, 16]),
                              random.choice([0, 30])),
                    service=random.choice(APPT_SERVICE_KEYS),
                    message=random.choice(APPT_MESSAGES),
                    status=status,
                ),
            )
            created_appts += created

        # Enquiries
        enquiry_statuses = ["pending", "pending", "contacted", "contacted",
                            "resolved", "resolved", "spam", "resolved"]
        created_enq = 0
        for i, (subject, message) in enumerate(ENQUIRIES):
            name = f"{FIRST_NAMES[(i * 3) % len(FIRST_NAMES)]} {LAST_NAMES[(i * 2) % len(LAST_NAMES)]}"
            _, created = Enquiry.objects.get_or_create(
                subject=subject,
                defaults=dict(
                    name=name,
                    email=f"{name.replace(' ', '.').lower()}@example.com",
                    phone="" if i % 4 == 3 else f"97890{i:05d}",  # some blank phones
                    message=message,
                    status=enquiry_statuses[i],
                ),
            )
            created_enq += created

        self.stdout.write(self.style.SUCCESS(
            f"Done. Products: {Product.objects.count()}, "
            f"Services: {Service.objects.count()}, "
            f"Appointments: {Appointment.objects.count()} (+{created_appts} new), "
            f"Enquiries: {Enquiry.objects.count()} (+{created_enq} new)."
        ))
