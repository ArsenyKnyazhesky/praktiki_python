"""Проверка работоспособности практической работы №20.

Запуск: python manage.py test
"""
import datetime
import io

from django.contrib.auth import get_user_model
from django.core import mail
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from PIL import Image

from .models import Author, Book, BookInstance, Status


def make_photo():
    """Минимальный корректный JPEG-файл для загрузки в форму."""
    buf = io.BytesIO()
    Image.new("RGB", (2, 2), "white").save(buf, "JPEG")
    return SimpleUploadedFile("photo.jpg", buf.getvalue(),
                              content_type="image/jpeg")


class PracticalWork20Tests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.tester = User.objects.create_user(
            username="Тестер_1", email="tester@example.com",
            password="tester12345")

        cls.ordered, _ = Status.objects.get_or_create(name="В заказе")
        cls.stock, _ = Status.objects.get_or_create(name="На складе")

        cls.author = Author.objects.create(
            first_name="Александр", last_name="Пушкин")
        cls.book = Book.objects.create(
            title="Дубровский", isbn="9785000000001",
            price="180.00", summary="Тестовая книга")

        cls.overdue = BookInstance.objects.create(
            book=cls.book, inv_nom="1", status=cls.ordered,
            borrower=cls.tester,
            due_back=datetime.date.today() - datetime.timedelta(days=7))
        cls.fresh = BookInstance.objects.create(
            book=cls.book, inv_nom="2", status=cls.ordered,
            borrower=cls.tester,
            due_back=datetime.date.today() + datetime.timedelta(days=7))

    def login(self):
        self.client.login(username="Тестер_1", password="tester12345")

    # --- главная страница и проверка подлинности входа ---

    def test_home_page(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Мир книг')
        self.assertContains(response, 'Вход')          # ссылка для гостя
        self.assertNotContains(response, 'Мои заказы')

    def test_sidebar_after_login(self):
        self.login()
        response = self.client.get(reverse('index'))
        self.assertContains(response, 'Выход')
        self.assertContains(response, 'Вошел: Тестер_1')
        self.assertContains(response, 'Мои заказы')
        self.assertContains(response, 'Редактор авторов')

    def test_logout(self):
        self.login()
        response = self.client.get(reverse('logout') + '?next=/')
        self.assertEqual(response.status_code, 302)
        response = self.client.get(reverse('index'))
        self.assertNotContains(response, 'Мои заказы')

    # --- список заказов пользователя ---

    def test_my_borrowed_requires_login(self):
        response = self.client.get(reverse('my-borrowed'))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response['Location'].startswith('/accounts/login/'))

    def test_my_borrowed_list(self):
        self.login()
        response = self.client.get(reverse('my-borrowed'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Дубровский')
        self.assertContains(response, 'просрочено')
        self.assertEqual(len(response.context['object_list']), 2)
        self.assertEqual(response.context['object_list'][0], self.overdue)

    def test_is_overdue_property(self):
        self.assertTrue(self.overdue.is_overdue)
        self.assertFalse(self.fresh.is_overdue)

    # --- формы работы с авторами ---

    def test_edit_authors_page(self):
        self.login()
        response = self.client.get(reverse('edit_authors'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Пушкин')
        self.assertContains(response, 'Добавить автора')

    def test_add_author(self):
        self.login()
        data = {
            'first_name': 'Илья',
            'last_name': 'Ильф',
            'date_of_birth': '1897-10-03',
            'about': 'Соавтор Евгения Петрова',
            'photo': make_photo(),
        }
        response = self.client.post(reverse('authors_add'), data)
        self.assertRedirects(response, reverse('authors-list'))
        self.assertTrue(Author.objects.filter(last_name='Ильф').exists())

    def test_add_author_invalid_form(self):
        self.login()
        response = self.client.post(reverse('authors_add'),
                                    {'first_name': '', 'last_name': ''})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)

    def test_edit_author_modelform(self):
        self.login()
        url = reverse('edit_author', args=[self.author.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        response = self.client.post(url, {
            'first_name': 'Александр',
            'last_name': 'Пушкин (изменён)',
            'date_of_birth': '1799-05-26',
            'about': 'Обновлённые сведения',
        })
        self.assertRedirects(response, reverse('edit_authors'))
        self.author.refresh_from_db()
        self.assertEqual(self.author.last_name, 'Пушкин (изменён)')

    def test_delete_author(self):
        self.login()
        response = self.client.get(reverse('delete', args=[self.author.pk]))
        self.assertRedirects(response, '/edit_authors/')
        self.assertFalse(Author.objects.filter(pk=self.author.pk).exists())

    # --- отправка письма о смене пароля ---

    def test_password_reset_sends_email(self):
        response = self.client.post(reverse('password_reset'),
                                    {'email': 'tester@example.com'})
        self.assertRedirects(response,
                             reverse('password_reset_done'))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Мир книг', mail.outbox[0].subject)
        self.assertIn('/accounts/reset/', mail.outbox[0].body)
