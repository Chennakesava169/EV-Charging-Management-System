import frappe


@frappe.whitelist()
def get_total_bookings():
    """Return total number of bookings"""
    return frappe.db.count("Booking")


@frappe.whitelist()
def get_bookings():
    """Return all bookings"""
    return frappe.get_all(
        "Booking",
        fields=[
            "name",
            "ev_user",
            "charging_station",
            "booking_date",
            "status"
        ]
    )


@frappe.whitelist()
def get_completed_bookings():
    """Return only completed bookings"""
    return frappe.get_all(
        "Booking",
        filters={
            "status": "Completed"
        },
        fields=[
            "name",
            "ev_user",
            "charging_station",
            "booking_date",
            "status"
        ]
    )


@frappe.whitelist()
def get_available_chargers():
    """Return all available chargers"""
    return frappe.get_all(
        "Charger",
        filters={
            "status": "Available"
        },
        fields=[
            "name",
            "charger_id",
            "charging_station",
            "charger_type",
            "power",
            "status"
        ]
    )