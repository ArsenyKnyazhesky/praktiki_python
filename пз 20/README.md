# Практическая работа №20 — «Работа с данными пользователя»

Проект «Мир книг» (Django). Продолжение практической работы №19.

## Что реализовано

1. **Отправка e-mail о смене пароля.** В `WebBooks/settings.py` настроены параметры
   SMTP Gmail (SSL, порт 465). Пароль приложения передаётся через переменные
   окружения `EMAIL_HOST_USER` / `EMAIL_HOST_PASSWORD`. Если пароль не задан —
   письма выводятся в консоль (имитация отправки).
2. **Проверка подлинности входа.** В `WebBooks/urls.py` подключены
   `django.contrib.auth.urls`, в `templates/registration/` созданы шаблоны
   входа, выхода и сброса пароля. В `templates/catalog/base.html` боковая панель
   показывает «Вход» для гостя и «Выход», имя пользователя, «Мои заказы»,
   «Редактор авторов» — для вошедшего.
3. **Заказы книг.** В модель `BookInstance` добавлены поле `borrower`
   (связь с `User`) и свойство `is_overdue`; миграция
   `0003_bookinstance_borrower.py`; изменения в `admin.py`; представление
   `LoanedBooksByUserListView`, маршрут `mybooks/` и шаблон со списком заказов
   (просроченные выделяются красным).
4. **Формы.** `catalog/forms.py` (`Form_add_author` и `AuthorModelForm`),
   представления `edit_authors`, `add_author`, `edit_author`, `delete`,
   шаблоны `edit_authors.html`, `authors_add.html`, `author_edit.html`
   и соответствующие маршруты.

## Запуск

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data        # тестовые данные и пользователи
python manage.py runserver
```

Откройте http://127.0.0.1:8000/

### Учётные записи (только для локальной работы)

| Логин | Пароль | Что делает |
|-------|--------|------------|
| `admin` | `admin12345` | суперпользователь, административная панель |
| `Тестер_1` | `tester12345` | тестовый заказчик, два заказа (один просрочен) |

### Реальная отправка почты через Gmail

```bash
set EMAIL_HOST_USER=my_address@gmail.com
set EMAIL_HOST_PASSWORD=пароль_приложения
python manage.py runserver
```

Без этих переменных письмо о смене пароля печатается в консоли сервера —
полученную ссылку можно сразу открыть в браузере.

## Проверка работоспособности

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test          # 12 тестов, все OK
python make_report.py          # пересоздать Отчет_ПЗ20.docx
```

Результаты проверки и снимки экрана (`screenshots/`) включены в
`Отчет_ПЗ20.docx`.
