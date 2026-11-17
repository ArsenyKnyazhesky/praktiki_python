"""Заполнение БД тестовыми данными сайта «Мир книг».

python manage.py seed_data
Создаёт жанры, авторов, книги, экземпляры, картинки-заглушки,
администратора admin / admin12345 и пользователя Тестер_1 / tester12345
с одним просроченным и одним непросроченным заказом (только для локальной работы!).
"""
import datetime
import io

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image as PILImage, ImageDraw

from catalog.models import (Author, Book, BookInstance, Genre, Language,
                            Publisher, Status)


ABOUT = {
    "Петров": "Евгений Петров — русский писатель, соавтор Ильи Ильфа.",
    "Ильф": "Илья Ильф — русский писатель, соавтор Евгения Петрова.",
    "Толстой": "Лев Толстой — русский писатель, автор романа «Война и мир».",
    "Пушкин": "Александр Пушкин — русский поэт, драматург и прозаик.",
    "Беляев": "Александр Беляев — русский писатель-фантаст.",
}


def placeholder(color, size=(300, 400)):
    """Простая картинка-заглушка (прямоугольник цвета и «корешок»)."""
    img = PILImage.new("RGB", size, color)
    d = ImageDraw.Draw(img)
    w, h = size
    d.rectangle([w * 0.1, h * 0.1, w * 0.9, h * 0.9], outline="white", width=6)
    d.rectangle([w * 0.1, h * 0.1, w * 0.2, h * 0.9], fill="white")
    buf = io.BytesIO()
    img.save(buf, "JPEG")
    return ContentFile(buf.getvalue())


class Command(BaseCommand):
    help = "Заполняет БД тестовыми данными"

    def handle(self, *args, **options):
        for name in ["Детективы", "Поэзия", "Приключения", "Проза",
                     "Фантастика", "Научно-техническая", "Учебная"]:
            Genre.objects.get_or_create(name=name)
        for name in ["Русский", "Английский"]:
            Language.objects.get_or_create(name=name)
        for name in ["Эксмо", "АСТ", "Просвещение"]:
            Publisher.objects.get_or_create(name=name)
        # порядок важен: «На складе» получает id = 2, как в методичке
        for name in ["В заказе", "На складе", "Продана"]:
            Status.objects.get_or_create(name=name)

        authors = {}
        data = [("Евгений", "Петров", datetime.date(1902, 10, 30), "#8e44ad"),
                ("Илья", "Ильф", datetime.date(1897, 10, 3), "#16a085"),
                ("Лев", "Толстой", datetime.date(1828, 8, 28), "#2c3e50"),
                ("Александр", "Пушкин", datetime.date(1799, 5, 26), "#c0392b"),
                ("Александр", "Беляев", datetime.date(1882, 3, 16), "#d35400")]
        for first, last, born, color in data:
            a, created = Author.objects.get_or_create(
                first_name=first, last_name=last,
                defaults={"date_of_birth": born})
            if not a.about:
                a.about = ABOUT[last]
                a.save()
            if not a.photo:
                a.photo.save(f"{last}_{first[0]}.jpg", placeholder(color, (300, 300)))
            authors[last] = a

        books = [
            ("Продавец воздуха", ["Беляев"], "Фантастика", "250.00", "#1abc9c"),
            ("Дубровский", ["Пушкин"], "Проза", "180.00", "#e67e22"),
            ("Война и мир", ["Толстой"], "Проза", "520.00", "#34495e"),
            ("Золотой теленок", ["Ильф", "Петров"], "Приключения", "310.00", "#f39c12"),
            ("12 стульев", ["Ильф", "Петров"], "Приключения", "290.00", "#27ae60"),
        ]
        ru = Language.objects.get(name="Русский")
        pub = Publisher.objects.get(name="Эксмо")
        statuses = {s.name: s for s in Status.objects.all()}
        pattern = ["На складе", "В заказе", "Продана"]
        for i, (title, auths, genre, price, color) in enumerate(books):
            book, created = Book.objects.get_or_create(
                title=title,
                defaults=dict(
                    genre=Genre.objects.get(name=genre), language=ru,
                    publisher=pub, price=price,
                    isbn="97850000000%02d" % (i + 1),
                    summary="Краткая аннотация книги «%s»." % title))
            if created:
                book.author.set([authors[a] for a in auths])
                book.photo.save(f"{title.replace(' ', '_')}.jpg", placeholder(color))
                for n in range(1, 4):
                    status = statuses[pattern[(i + n) % 3]]
                    BookInstance.objects.create(
                        book=book, inv_nom=str(n), status=status,
                        due_back=None if status.name == "На складе"
                        else datetime.date.today() + datetime.timedelta(days=7 * n))

        User = get_user_model()
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@example.com", "admin12345")
            self.stdout.write("Создан администратор: admin / admin12345")

        # Практическая работа №20: заказчик и его заказы
        tester, created = User.objects.get_or_create(
            username="Тестер_1",
            defaults={"email": "tester@example.com"})
        if not tester.check_password("tester12345"):
            tester.set_password("tester12345")
            tester.save()
            self.stdout.write("Создан пользователь: Тестер_1 / tester12345")

        loaned = BookInstance.objects.filter(
            status__name="В заказе").order_by("id")[:2]
        for index, instance in enumerate(loaned):
            instance.borrower = tester
            # первый заказ просрочен, второй — с будущей датой возврата
            instance.due_back = datetime.date.today() + datetime.timedelta(
                days=-7 if index == 0 else 7)
            instance.save()

        self.stdout.write(self.style.SUCCESS("Тестовые данные добавлены."))
