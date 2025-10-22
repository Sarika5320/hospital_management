from django import template
from datetime import date

register = template.Library()

@register.filter
def calculate_age(dob):
    today = date.today()
    years = today.year - dob.year
    months = today.month - dob.month
    if today.day < dob.day:
        months -= 1
    if months < 0:
        years -= 1
        months += 12
    return f"{years}y {months}m"