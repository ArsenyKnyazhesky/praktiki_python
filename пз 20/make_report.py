"""Генерация отчёта к практической работе №20 ( Отчет_ПЗ20.docx ).

Запуск из папки пз 20:  python make_report.py
"""
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

BASE = Path(__file__).resolve().parent
SHOTS = BASE / 'screenshots'
OUT = BASE / 'Отчет_ПЗ20.docx'


def add_code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1)
    run = p.add_run(text)
    run.font.name = 'Consolas'
    run.font.size = Pt(10)
    return p


def add_shot(doc, filename, caption):
    path = SHOTS / filename
    if path.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path), width=Cm(15.5))
        c = doc.add_paragraph(caption)
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        c.runs[0].italic = True
        c.runs[0].font.size = Pt(11)


doc = Document()
for section in doc.sections:
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(1.5)

style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(14)

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('ПРАКТИЧЕСКАЯ РАБОТА №20\nТема: «Работа с данными пользователя»')
r.bold = True
r.font.size = Pt(18)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run('Дисциплина: Django. Разработка веб-приложений на Python\n'
          'Выполнил: студент группы ____________________ ________________ / ____________/'
          ).font.size = Pt(12)

doc.add_heading('Цель работы', level=1)
doc.add_paragraph('Научиться работать с данными пользователя: настроить отправку '
                  'e-mail, реализовать вход/выход пользователя, формировать страницы '
                  'заказов книг и работать с HTML-формами создания, редактирования '
                  'и удаления данных на примере сайта «Мир книг».')

doc.add_heading('1. Настройка отправки сообщения о смене пароля', level=1)
doc.add_paragraph('В settings.py добавлены параметры почтового клиента. '
                  'Пароль приложения Gmail задаётся через переменные окружения '
                  'EMAIL_HOST_USER и EMAIL_HOST_PASSWORD. Если пароль не задан, '
                  'используется пробная отправка в консоль (имитация отправки); '
                  'при наличии пароля — реальная отправка через SMTP-сервер Gmail '
                  'с SSL-шифрованием на порту 465:')
add_code(doc,
         "EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'\n"
         "# при наличии пароля приложения:\n"
         "EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'\n"
         "EMAIL_HOST = 'smtp.gmail.com'\nEMAIL_USE_SSL = True\nEMAIL_PORT = 465")
doc.add_paragraph('В WebBooks/urls.py подключены встроенные представления '
                  'django.contrib.auth.urls (login, logout, password_reset), '
                  'а в templates/registration/ созданы шаблоны входа, выхода '
                  'и сброса пароля.')

doc.add_heading('2. Проверка подлинности входа пользователя', level=1)
doc.add_paragraph('В боковой панели base.html добавлена проверка '
                  '{{ user.is_authenticated }}. Для гостя показывается ссылка '
                  '«Вход», для вошедшего пользователя — имя, ссылки «Выход», '
                  '«Редактор авторов» и «Мои заказы». '
                  'Фрагмент ?next={{request.path}} возвращает пользователя '
                  'на ту же страницу после входа/выхода.')
add_shot(doc, '01_home_anonymous.png', 'Рис. 1. Главная страница для неавторизованного пользователя')
add_shot(doc, '02_login.png', 'Рис. 2. Страница идентификации пользователя')
add_shot(doc, '03_home_logged.png', 'Рис. 3. Главная страница после успешного входа (Тестер_1)')

doc.add_heading('3. Страницы заказов книг', level=1)
doc.add_paragraph('Модель BookInstance дополнена связью «один ко многим» '
                  'с моделью пользователя (поле borrower) и свойством is_overdue, '
                  'проверяющим просрочку возврата. Поле borrower добавлено '
                  'в административную панель (list_display и fieldsets). '
                  'Создано представление LoanedBooksByUserListView на базе '
                  'LoginRequiredMixin и ListView, маршрут mybooks/ и шаблон '
                  'bookinstance_list_borrowed_user.html. Просроченные заказы '
                  'выделяются красным цветом.')
add_code(doc,
         "class LoanedBooksByUserListView(LoginRequiredMixin, generic.ListView):\n"
         "    model = BookInstance\n"
         "    template_name = 'catalog/bookinstance_list_borrowed_user.html'\n"
         "    paginate_by = 10\n\n"
         "    def get_queryset(self):\n"
         "        return BookInstance.objects.filter(\n"
         "            borrower=self.request.user).filter(\n"
         "            status__name='В заказе').order_by('due_back')")
add_shot(doc, '04_my_borrowed.png', 'Рис. 4. Список книг, заказанных пользователем (одна просрочена)')

doc.add_heading('4. Работа с формами', level=1)
doc.add_paragraph('Создано представление edit_authors и шаблон edit_authors.html '
                  'со ссылками «Добавить автора», «Изменить», «Удалить». '
                  'Форма Form_add_author (на базе forms.Form) служит для добавления '
                  'автора, представление add_author обрабатывает POST-запрос, '
                  'загружает файл фотографии и сохраняет объект в БД. '
                  'Удаление выполняет представление delete. '
                  'Для редактирования применена форма AuthorModelForm '
                  '(на базе ModelForm) и представление edit_author.')
add_code(doc,
         "class Form_add_author(forms.Form):\n"
         "    first_name = forms.CharField(label='Имя автора')\n"
         "    last_name = forms.CharField(label='Фамилия автора')\n"
         "    date_of_birth = forms.DateField(label='Дата рождения', ...)\n"
         "    about = forms.CharField(label='Сведения об авторе', widget=forms.Textarea)\n"
         "    photo = forms.ImageField(label='Фото автора')")
add_shot(doc, '05_edit_authors.png', 'Рис. 5. Список авторов для редактирования')
add_shot(doc, '06_add_author.png', 'Рис. 6. Форма добавления нового автора')

doc.add_heading('5. Проверка работоспособности', level=1)
doc.add_paragraph('Проект проверен следующими командами:')
add_code(doc,
         'python manage.py check                  -> System check identified no issues\n'
         'python manage.py makemigrations --check --dry-run -> No changes detected\n'
         'python manage.py migrate                -> все миграции применены\n'
         'python manage.py seed_data              -> тестовые данные добавлены\n'
         'python manage.py test                   -> Ran 12 tests ... OK')
doc.add_paragraph('Автоматические тесты (catalog/tests.py) проверяют: главную страницу '
                  'и ссылку «Вход» для гостя, боковую панель после входа, выход из '
                  'системы, требование аутентификации для /mybooks/, список заказов '
                  'и свойство is_overdue, страницу редактора авторов, добавление '
                  'автора (в том числе с неверными данными), редактирование через '
                  'ModelForm, удаление автора и отправку письма о смене пароля.')

doc.add_heading('Ответы на контрольные вопросы', level=1)
questions = [
    ('Что такое аутентификация и чем она отличается от авторизации?',
     'Аутентификация — проверка подлинности пользователя (LoginView, пара '
     '«имя пользователя / пароль»). Авторизация — проверка прав доступа к '
     'ресурсу (например, LoginRequiredMixin или permission_required).'),
    ('Как шаблон узнаёт, вошёл пользователь в систему или нет?',
     'AuthenticationMiddleware помещает пользователя в request.user, а '
     'контекстный процессор auth — в переменную шаблона {{ user }}. '
     'Проверка {{ user.is_authenticated }} возвращает True для вошедшего '
     'пользователя.'),
    ('Для чего служит ?next={{request.path}} в ссылках входа/выхода?',
     'Параметр next сохраняет адрес текущей страницы. После успешного входа '
     'или выхода Django перенаправляет пользователя обратно на неё.'),
    ('Что делает LoginRequiredMixin?',
     'Не допускает вызов представления неаутентифицированным пользователем '
     'и перенаправляет его на страницу входа (LOGIN_URL).'),
    ('Чем отличается ForeignKey от ManyToManyField?',
     'ForeignKey реализует связь «один ко многим» (один заказчик — много '
     'экземпляров книг). ManyToManyField — связь «многие ко многим» '
     '(одна книга может иметь нескольких авторов, и наоборот).'),
    ('Как работает свойство is_overdue?',
     'Сравнивает дату возврата due_back с текущей датой (date.today()). '
     'Если срок возврата прошел, возвращается True, и шаблон выделяет строку '
     'красным цветом (класс text-danger).'),
    ('В чём разница между Form и ModelForm?',
     'Form — обычная форма, все поля описываются вручную. ModelForm строит '
     'поля автоматически на основе модели и умеет сохранять объект методом save().'),
    ('Для чего нужен тег {% csrf_token %} в форме?',
     'Он добавляет скрытое поле с токеном, защищающим от подделки '
     'межсайтовых запросов (CSRF). Django проверяет токен в POST-запросе.'),
    ('Как Django отправляет письма и что такое EMAIL_BACKEND?',
     'EMAIL_BACKEND задаёт способ отправки: console.EmailBackend выводит '
     'письмо в терминал, smtp.EmailBackend отправляет его через SMTP-сервер. '
     'Для Gmail используются SSL, хост smtp.gmail.com и порт 465.'),
    ('Что такое миграции и зачем они нужны?',
     'Миграции — файлы с описанием изменений моделей. Команда makemigrations '
     'создаёт их, migrate применяет к БД, позволяя сохранить данные при '
     'изменении структуры таблиц.'),
]
for i, (q, a) in enumerate(questions, 1):
    p = doc.add_paragraph()
    p.add_run(f'{i}. {q}').bold = True
    doc.add_paragraph(a)

doc.add_heading('Вывод', level=1)
doc.add_paragraph('В ходе практической работы реализована отправка письма о смене '
                  'пароля, проверка подлинности входа пользователя, формирование '
                  'страницы заказанных книг с выделением просроченных заказов, '
                  'а также добавление, редактирование и удаление авторов через '
                  'HTML-формы. Работоспособность проекта подтверждена 12 '
                  'автоматическими тестами и просмотром страниц в браузере.')

doc.save(OUT)
print('Отчёт сохранён:', OUT)
