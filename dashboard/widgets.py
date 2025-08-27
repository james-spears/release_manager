from django.forms import widgets


class DateTimeInput(widgets.DateTimeInput):
    input_type = "datetime-local"
