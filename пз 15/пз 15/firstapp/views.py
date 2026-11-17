# python manage.py runserver
from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.utils.html import escape

from . import forms


def index(request):
    my_text = "Изучаем формы Django"
    context = {"my_text": my_text}
    return render(request, "firstapp/index.html", context)


def about(request):
    return render(request, "firstapp/about.html")


def contact(request):
    return render(request, "firstapp/contact.html")


# ---------- обработчики успешной отправки ----------

def server_validation_ok(request, form):
    name = form.cleaned_data["name"]
    return HttpResponse(
        "<h2>Имя введено корректно – {0} </h2>".format(escape(name)))


def post_ok(request, form):
    name = request.POST.get("name")  # значение поля «Имя»
    age = request.POST.get("age")    # значение поля «Возраст»
    output = "<h2>Пользователь</h2><h3>Имя - {0}, Возраст – {1} </h3>".format(
        escape(name), escape(age))
    return HttpResponse(output)


# ---------- описание всех примеров занятия ----------
# mode — способ вывода формы в шаблоне my_form.html
DEMOS = {
    "combofield": dict(
        group="Сложные поля", title="ComboField", form=forms.ComboFieldForm,
        mode="table"),
    "multivaluefield": dict(
        group="Сложные поля", title="MultiValueField (простой пример)",
        form=forms.MultiValueFieldForm, mode="table"),
    "phonefield": dict(
        group="Сложные поля", title="MultiValueField (свой класс PhoneField)",
        form=forms.PhoneFieldForm, mode="table"),
    "splitdatetimefield": dict(
        group="Сложные поля", title="SplitDateTimeField",
        form=forms.SplitDateTimeFieldForm, mode="table"),

    "widget-default": dict(
        group="Настройка формы и её полей", title="Виджет по умолчанию (TextInput)",
        form=forms.WidgetDefaultForm, mode="table"),
    "widget-textarea": dict(
        group="Настройка формы и её полей", title="Параметр widget: Textarea",
        form=forms.WidgetTextareaForm, mode="table", align_left=True),
    "initial": dict(
        group="Настройка формы и её полей", title="Начальные значения (initial)",
        form=forms.InitialForm, mode="table", align_left=True),
    "order-class": dict(
        group="Настройка формы и её полей", title="Порядок полей: field_order в классе формы",
        form=forms.FieldOrderClassForm, mode="table", align_left=True),
    "order-view": dict(
        group="Настройка формы и её полей", title="Порядок полей: field_order в представлении",
        form=forms.FieldOrderViewForm, mode="table", align_left=True,
        kwargs={"field_order": ["age", "name"]}),
    "help-text": dict(
        group="Настройка формы и её полей", title="Подсказки (help_text)",
        form=forms.HelpTextForm, mode="table", align_left=True),
    "view-modes": dict(
        group="Настройка формы и её полей", title="Вид формы: as_table, as_ul, as_p",
        form=forms.HelpTextForm, mode="three"),

    "validation": dict(
        group="Проверка (валидация) данных", title="Обязательные поля (required)",
        form=forms.ValidationForm, mode="table", heading="Валидация данных"),
    "validation-optional": dict(
        group="Проверка (валидация) данных", title="required=False, min/max_length, min/max_value",
        form=forms.ValidationOptionalForm, mode="table", heading="Валидация данных"),
    "server-validation": dict(
        group="Проверка (валидация) данных", title="Проверка на стороне сервера (novalidate)",
        form=forms.ServerValidationForm, mode="table", heading="Валидация данных",
        novalidate=True, handler=server_validation_ok, server_error=True),

    "detail": dict(
        group="Детальная настройка и стилизация", title="Детальная настройка полей (цикл for)",
        form=forms.ClientForm, mode="loop", heading="Валидация группы полей",
        novalidate=True),
    "styling": dict(
        group="Детальная настройка и стилизация", title="Стилизация группы полей",
        form=forms.StyledForm, mode="styled", heading="Стилизация группы полей",
        novalidate=True),
    "css-classes": dict(
        group="Детальная настройка и стилизация", title="required_css_class и error_css_class",
        form=forms.CssClassForm, mode="cssclass", heading="Стилизация группы полей",
        novalidate=True),
    "widget-attrs": dict(
        group="Детальная настройка и стилизация", title="Стили через attrs виджетов",
        form=forms.WidgetAttrsForm, mode="widgetattrs", heading="Стилизация группы полей",
        novalidate=True),
    "post": dict(
        group="Детальная настройка и стилизация", title="Отправка данных POST-запросом",
        form=forms.ClientForm, mode="loop", heading="Отправка данных на сервер",
        handler=post_ok),
}


def my_form_list(request):
    groups = {}
    for slug, cfg in DEMOS.items():
        groups.setdefault(cfg["group"], []).append((slug, cfg["title"]))
    return render(request, "firstapp/my_form_list.html", {"groups": groups})


def my_form(request, slug):
    cfg = DEMOS.get(slug)
    if cfg is None:
        raise Http404("Такого примера нет")
    kwargs = cfg.get("kwargs", {})
    if request.method == "POST":
        userform = cfg["form"](request.POST, **kwargs)
        if userform.is_valid():
            if "handler" in cfg:
                return cfg["handler"](request, userform)
            items = [(userform.fields[k].label, v)
                     for k, v in userform.cleaned_data.items()]
            return render(request, "firstapp/result.html",
                          {"items": items, "title": cfg["title"]})
        if cfg.get("server_error"):
            return HttpResponse("Ошибка ввода данных")
    else:
        userform = cfg["form"](**kwargs)
    context = {
        "form": userform,
        "title": cfg["title"],
        "heading": cfg.get("heading", cfg["title"]),
        "mode": cfg["mode"],
        "novalidate": cfg.get("novalidate", False),
        "align_left": cfg.get("align_left", False),
    }
    return render(request, "firstapp/my_form.html", context)
