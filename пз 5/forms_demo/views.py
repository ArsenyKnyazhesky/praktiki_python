from django.shortcuts import render

from .forms import UserForm


def index(request):
    if request.method == "POST":
        form = UserForm(request.POST, request.FILES)
        if form.is_valid():
            return render(request, "index.html", {"form": form, "data": form.cleaned_data})
    else:
        form = UserForm()
    return render(request, "index.html", {"form": form})