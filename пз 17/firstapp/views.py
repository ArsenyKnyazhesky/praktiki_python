# python manage.py runserver
from django.contrib import messages
from django.http import HttpResponseNotFound
from django.shortcuts import redirect, render

from .forms import (AudioForm, CourseForm, FileForm, ImageForm, StudentForm,
                    UserForm, VideoForm)
from .models import (Account, AudioFile, Course, File, Image, Person,
                     Student, User, VideoFile)


def index(request):
    my_text = 'Изучаем модели Django'
    people_kol = Person.object_person.count()
    context = {'my_text': my_text, "people_kol": people_kol}
    return render(request, "firstapp/index.html", context)


def about(request):
    return render(request, "firstapp/about.html")


def contact(request):
    return render(request, "firstapp/contact.html")


# ---------- Клиенты: чтение и запись ----------
def my_form(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()  # запись данных в БД
            return redirect('my_form')
    else:
        form = UserForm()
    context = {
        'my_text': 'Сведения о клиентах',
        "people": Person.object_person.all(),
        "form": form,
    }
    return render(request, "firstapp/my_form.html", context)


# ---------- Клиенты: изменение и удаление ----------
def edit_form(request, id):
    try:
        person = Person.object_person.get(id=id)
    except Person.DoesNotExist:
        return HttpResponseNotFound("<h2>Объект не найден</h2>")
    # пользователь вернул отредактированные данные
    if request.method == "POST":
        person.name = request.POST.get("name")
        person.age = request.POST.get("age")
        person.save()
        return redirect('my_form')
    # пользователь отправляется на редактирование
    return render(request, "firstapp/edit_form.html", {"person": person})


def delete(request, id):
    try:
        person = Person.object_person.get(id=id)
        person.delete()
        return redirect('my_form')
    except Person.DoesNotExist:
        return HttpResponseNotFound("<h2>Объект не найден</h2>")


# ---------- Изображения ----------
def form_up_img(request):
    if request.method == 'POST':
        form = ImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('form_up_img')
    else:
        form = ImageForm()
    context = {'my_text': 'Загруженные изображения',
               "my_img": Image.obj_img.all(), "form": form}
    return render(request, 'firstapp/form_up_img.html', context)


def delete_img(request, id):
    try:
        img = Image.obj_img.get(id=id)
        img.delete()  # файл удалит пакет django-cleanup
        return redirect('form_up_img')
    except Image.DoesNotExist:
        return HttpResponseNotFound("<h2>Объект не найден</h2>")


# ---------- Файлы PDF ----------
def form_up_pdf(request):
    if request.method == 'POST':
        form = FileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('form_up_pdf')
    else:
        form = FileForm()
    context = {'my_text': 'Загруженные файлы',
               "file_obj": File.objects.all(), "form": form}
    return render(request, 'firstapp/form_up_pdf.html', context)


def delete_pdf(request, id):
    try:
        pdf = File.objects.get(id=id)
        pdf.delete()
        return redirect('form_up_pdf')
    except File.DoesNotExist:
        return HttpResponseNotFound("<h2>Объект не найден</h2>")


# ---------- Видеофайлы ----------
def form_up_video(request):
    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('form_up_video')
    else:
        form = VideoForm()
    context = {'my_text': 'Загруженные видео файлы',
               "file_obj": VideoFile.obj_video.all(), "form": form}
    return render(request, 'firstapp/form_up_video.html', context)


def delete_video(request, id):
    try:
        video = VideoFile.obj_video.get(id=id)
        video.delete()
        return redirect('form_up_video')
    except VideoFile.DoesNotExist:
        return HttpResponseNotFound("<h2>Объект не найден</h2>")


# ---------- Аудиофайлы ----------
def form_up_audio(request):
    if request.method == 'POST':
        form = AudioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('form_up_audio')
    else:
        form = AudioForm()
    context = {'my_text': 'Загруженные аудио файлы',
               "file_obj": AudioFile.obj_audio.all(), "form": form}
    return render(request, 'firstapp/form_up_audio.html', context)


def delete_audio(request, id):
    try:
        audio = AudioFile.obj_audio.get(id=id)
        audio.delete()
        return redirect('form_up_audio')
    except AudioFile.DoesNotExist:
        return HttpResponseNotFound("<h2>Объект не найден</h2>")


# ---------- Связи между таблицами ----------
def relations(request):
    if request.method == "POST":
        action = request.POST.get("action")
        handler = ACTIONS.get(action)
        if handler:
            handler(request)
        return redirect('relations')
    context = {
        "students": Student.objects.prefetch_related("courses"),
        "courses": Course.objects.prefetch_related("student_set"),
        "users": User.objects.all(),
        "accounts": Account.objects.select_related("user"),
        "course_form": CourseForm(),
        "student_form": StudentForm(),
    }
    return render(request, "firstapp/relations.html", context)


def act_add_course(request):
    form = CourseForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Курс добавлен.")
    else:
        messages.error(request, "Курс не добавлен: проверьте название.")


def act_add_student(request):
    form = StudentForm(request.POST)
    if form.is_valid():
        form.save()  # ModelForm сам сохранит и связи «многие ко многим»
        messages.success(request, "Студент добавлен.")
    else:
        messages.error(request, "Студент не добавлен: проверьте имя.")


def act_m2m_demo(request):
    """Код из методички (get_or_create — чтобы повторный запуск не плодил дубли)."""
    stud_viktor, _ = Student.objects.get_or_create(name="Виктор")
    stud_viktor.courses.get_or_create(name="Математика")
    all_courses = Student.objects.get(name="Виктор").courses.all()
    all_student = Student.objects.filter(courses__name="Математика")

    kurs_python, _ = Course.objects.get_or_create(name="Python")
    kurs_python.student_set.add(stud_viktor)
    alex, _ = Student.objects.get_or_create(name="Александр")
    kurs_python.student_set.add(alex)
    students = kurs_python.student_set.all()
    number = kurs_python.student_set.count()

    messages.success(
        request,
        "Курсы Виктора: {0}. Студенты курса «Математика»: {1}. "
        "Студенты курса «Python»: {2} (всего {3}).".format(
            ", ".join(c.name for c in all_courses),
            ", ".join(s.name for s in all_student),
            ", ".join(s.name for s in students), number))


def act_m2m_remove(request):
    kurs_python = Course.objects.filter(name="Python").first()
    alex = Student.objects.filter(name="Александр").first()
    if kurs_python and alex:
        kurs_python.student_set.remove(alex)
        messages.success(request, "Александр удалён с курса «Python».")
    else:
        messages.error(request, "Сначала выполните пример «многие ко многим».")


def act_m2m_clear(request):
    kurs_python = Course.objects.filter(name="Python").first()
    if kurs_python:
        kurs_python.student_set.clear()
        messages.success(request, "Все студенты удалены с курса «Python».")
    else:
        messages.error(request, "Курса «Python» ещё нет.")


def act_o2o_demo(request):
    """Код из методички для связи «один к одному»."""
    alex, _ = User.objects.get_or_create(name="Александр")
    if hasattr(alex, "account"):
        messages.error(request, "У пользователя «Александр» уже есть учётная запись.")
        return
    acc = Account(login="1234", password="6565")
    alex.account = acc
    alex.account.save()
    messages.success(request, "Создан пользователь «Александр» с учётной записью.")


def act_o2o_update(request):
    alex = User.objects.filter(name__in=["Александр", "Саша"]).first()
    if alex is None or not hasattr(alex, "account"):
        messages.error(request, "Сначала выполните пример «один к одному».")
        return
    alex.account.login = "qwerty"
    alex.account.password = "123456"
    alex.account.save()
    acc = Account.objects.get(user=alex)
    acc.user.name = "Саша"      # изменяем связанного пользователя
    acc.user.save()
    messages.success(request, "Данные учётной записи и имя пользователя изменены.")


def act_o2o_delete(request):
    alex = User.objects.filter(name__in=["Александр", "Саша"]).first()
    if alex:
        alex.delete()  # on_delete=CASCADE удалит и учётную запись
        messages.success(request, "Пользователь удалён вместе с учётной записью (CASCADE).")
    else:
        messages.error(request, "Пользователь не найден.")


ACTIONS = {
    "add_course": act_add_course,
    "add_student": act_add_student,
    "m2m_demo": act_m2m_demo,
    "m2m_remove": act_m2m_remove,
    "m2m_clear": act_m2m_clear,
    "o2o_demo": act_o2o_demo,
    "o2o_update": act_o2o_update,
    "o2o_delete": act_o2o_delete,
}
