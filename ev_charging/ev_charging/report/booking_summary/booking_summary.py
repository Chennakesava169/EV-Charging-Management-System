import frappe


def execute(filters=None):
    columns = [
        {"label": "Booking ID", "fieldname": "name", "fieldtype": "Data", "width": 150},
        {"label": "EV User", "fieldname": "ev_user", "fieldtype": "Link", "options": "EV User", "width": 150},
        {"label": "Charging Station", "fieldname": "charging_station", "fieldtype": "Link", "options": "Chargjng Station", "width": 180},
        {"label": "Booking Date", "fieldname": "booking_date", "fieldtype": "Date", "width": 120},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 120},
    ]

    data = frappe.get_all(
        "Booking",
        fields=[
            "name",
            "ev_user",
            "charging_station",
            "booking_date",
            "status",
        ],
    )

    return columns, data
