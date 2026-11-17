from django.http import Http404
from django.shortcuts import render

from . import forms

# slug -> (класс формы, название поля)
FORMS = {
    "filefield": (forms.FileFieldForm, "FileField"),
    "filepathfield": (forms.FilePathFieldForm, "FilePathField"),
    "filepathfield-folders": (forms.FilePathFieldFoldersForm, "FilePathField (файлы и каталоги)"),
    "floatfield": (forms.FloatFieldForm, "FloatField"),
    "genericipaddressfield": (forms.GenericIPAddressFieldForm, "GenericIPAddressField"),
    "imagefield": (forms.ImageFieldForm, "ImageField"),
    "integerfield": (forms.IntegerFieldForm, "IntegerField"),
    "jsonfield": (forms.JSONFieldForm, "JSONField"),
    "multiplechoicefield": (forms.MultipleChoiceFieldForm, "MultipleChoiceField"),
    "nullbooleanfield": (forms.NullBooleanFieldForm, "NullBooleanField"),
    "regexfield": (forms.RegexFieldForm, "RegexField"),
    "slugfield": (forms.SlugFieldForm, "SlugField"),
    "timefield": (forms.TimeFieldForm, "TimeField"),
    "typedchoicefield": (forms.TypedChoiceFieldForm, "TypedChoiceField"),
    "typedmultiplechoicefield": (forms.TypedMultipleChoiceFieldForm, "TypedMultipleChoiceField"),
    "urlfield": (forms.URLFieldForm, "URLField"),
    "uuidfield": (forms.UUIDFieldForm, "UUIDField"),
}


def index(request):
    items = [(slug, title) for slug, (_, title) in FORMS.items()]
    return render(request, "myapp/index.html", {"items": items})


def my_form(request, slug):
    if slug not in FORMS:
        raise Http404("Такого поля нет")
    form_class, title = FORMS[slug]
    result = None
    if request.method == "POST":
        form = form_class(request.POST, request.FILES)
        if form.is_valid():
            # для файлов показываем имя, для остальных — значение и его тип
            result = {k: f"{getattr(v, 'name', v)!r} ({type(v).__name__})"
                      for k, v in form.cleaned_data.items()}
    else:
        form = form_class()
    return render(request, "myapp/my_form.html",
                  {"form": form, "title": title, "result": result})
