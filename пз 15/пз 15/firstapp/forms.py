import re

from django import forms


# ---------- Сложные поля ----------

class ComboFieldForm(forms.Form):
    """ComboField: значение проверяется каждым из перечисленных полей."""
    combo_text = forms.ComboField(
        label="Введите данные",
        help_text="Адрес электронной почты, не длиннее 20 символов",
        fields=[
            forms.CharField(max_length=20),
            forms.EmailField()])


class MultiValueFieldForm(forms.Form):
    """Упрощённый пример из методички (поле MultiValueField «как есть»)."""
    combo_text = forms.MultiValueField(
        label="Комплексное поле",
        fields=(
            forms.CharField(max_length=20),
            forms.EmailField()))


class PhoneWidget(forms.MultiWidget):
    """Виджет из трёх текстовых полей для телефона."""

    def __init__(self, attrs=None):
        widgets = [
            forms.TextInput(attrs={"size": 3, "placeholder": "7"}),
            forms.TextInput(attrs={"size": 4, "placeholder": "495"}),
            forms.TextInput(attrs={"size": 8, "placeholder": "1234567"}),
        ]
        super().__init__(widgets, attrs)

    def decompress(self, value):
        if value:
            digits = re.sub(r"\D", "", value)
            return [digits[:1], digits[1:4], digits[4:]]
        return [None, None, None]


class PhoneField(forms.MultiValueField):
    """Самостоятельный класс на основе MultiValueField (идея из методички)."""
    widget = PhoneWidget

    def __init__(self, **kwargs):
        fields = (
            forms.RegexField(regex=r"^\d{1,3}$",
                             error_messages={"invalid": "Код страны: 1–3 цифры."}),
            forms.RegexField(regex=r"^\d{3}$",
                             error_messages={"invalid": "Код города: 3 цифры."}),
            forms.RegexField(regex=r"^\d{7}$",
                             error_messages={"invalid": "Номер: 7 цифр."}),
        )
        super().__init__(fields=fields, require_all_fields=True, **kwargs)

    def compress(self, data_list):
        if data_list:
            return "+{0} ({1}) {2}".format(*data_list)
        return ""


class PhoneFieldForm(forms.Form):
    phone = PhoneField(label="Телефон",
                       help_text="Код страны, код города и номер")


class SplitDateTimeFieldForm(forms.Form):
    date_time = forms.SplitDateTimeField(
        label="Введите дату и время",
        help_text="Например: 25.12.2025 и 14:30")


# ---------- Настройка формы и её полей ----------

class WidgetDefaultForm(forms.Form):
    name = forms.CharField(label="Имя")
    age = forms.IntegerField(label="Возраст")
    comment = forms.CharField(label="Комментарий")


class WidgetTextareaForm(forms.Form):
    name = forms.CharField(label="Имя")
    age = forms.IntegerField(label="Возраст")
    comment = forms.CharField(label="Комментарий", widget=forms.Textarea)


class InitialForm(forms.Form):
    name = forms.CharField(label="Имя", initial="Введите ФИО")
    age = forms.IntegerField(label="Возраст", initial=18)
    comment = forms.CharField(label="Комментарий", widget=forms.Textarea)


class FieldOrderClassForm(forms.Form):
    name = forms.CharField(label="Имя", initial="Введите ФИО")
    age = forms.IntegerField(label="Возраст", initial=18)
    field_order = ["age", "name"]


class FieldOrderViewForm(forms.Form):
    # порядок здесь: name, age; в представлении он переопределяется
    name = forms.CharField(label="Имя", initial="Введите ФИО")
    age = forms.IntegerField(label="Возраст", initial=18)


class HelpTextForm(forms.Form):
    name = forms.CharField(label="Имя", help_text="Введите ФИО")
    age = forms.IntegerField(label="Возраст", help_text="Введите возраст")


# ---------- Валидация ----------

class ValidationForm(forms.Form):
    name = forms.CharField(label="Имя")
    age = forms.IntegerField(label="Возраст")
    email = forms.EmailField(label="Электронный адрес")
    reklama = forms.BooleanField(label="Согласны получать рекламу")


class ValidationOptionalForm(forms.Form):
    """required=False, min/max_length, min/max_value, decimal_places."""
    name = forms.CharField(label="Имя", min_length=2, max_length=20)
    age = forms.IntegerField(label="Возраст", min_value=1, max_value=120)
    weight = forms.DecimalField(label="Вес, кг", min_value=3, max_value=200,
                                decimal_places=2)
    reklama = forms.BooleanField(label="Согласны получать рекламу",
                                 required=False)


class ServerValidationForm(forms.Form):
    name = forms.CharField(label="Имя")


# ---------- Детальная настройка и стилизация ----------

class ClientForm(forms.Form):
    name = forms.CharField(label="Имя клиента")
    age = forms.IntegerField(label="Возраст клиента")


class StyledForm(forms.Form):
    name = forms.CharField(label="Имя клиента", min_length=3,
                           help_text="Не менее 3-х символов")
    age = forms.IntegerField(label="Возраст клиента",
                             min_value=1, max_value=120,
                             help_text="От 1 до 120 лет")


class CssClassForm(forms.Form):
    name = forms.CharField(label="Имя клиента", min_length=3,
                           help_text="Не менее 3-х символов")
    age = forms.IntegerField(label="Возраст клиента",
                             min_value=1, max_value=120,
                             help_text="От 1 до 120 лет")
    required_css_class = "field"
    error_css_class = "error"


class WidgetAttrsForm(forms.Form):
    name = forms.CharField(label="Имя клиента",
                           widget=forms.TextInput(attrs={"class": "myfield"}))
    age = forms.IntegerField(label="Возраст клиента",
                             widget=forms.NumberInput(attrs={"class": "myfield"}))
