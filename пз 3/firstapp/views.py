from django.shortcuts import render


def index(request):
    data = {
        "age": 50,
        "cat": ["Ноутбуки", "Принтеры", "Сканеры", "Диски", "Шнуры"],
    }
    return render(request, "firstapp/index.html", context=data)


def about(request):
    return render(request, "firstapp/about.html")