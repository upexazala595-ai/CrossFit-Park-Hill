from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render


def staff_required(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(staff_required)
def index(request):
    return render(request, "administration/index.html")
