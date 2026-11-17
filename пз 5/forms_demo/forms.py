from django import forms


class UserForm(forms.Form):
    file = forms.ImageField(label="Изображение")
    date = forms.DateField(label="Введите дату")
    time = forms.TimeField(label="Введите время")
    date_time = forms.DateTimeField(label="Введите дату и время")
    time_delta = forms.DurationField(label="Введите промежуток времени")
    split_date_time = forms.SplitDateTimeField(label="Введите дату и время (раздельно)")
    num_int = forms.IntegerField(label="Введите целое число")
    num_dec = forms.DecimalField(label="Введите десятичное число", decimal_places=2)
    num_float = forms.FloatField(label="Введите число")
    ling = forms.ChoiceField(label="Выберите язык",
                             choices=((1, "Английский"),
                                      (2, "Немецкий"),
                                      (3, "Французский")))
    city = forms.TypedChoiceField(label="Выберите город",
                                  coerce=int,
                                  empty_value=None,
                                  choices=((1, "Москва"),
                                           (2, "Воронеж"),
                                           (3, "Курск")))
    country = forms.MultipleChoiceField(label="Выберите страны",
                                        choices=((1, "Англия"),
                                                 (2, "Германия"),
                                                 (3, "Испания"),
                                                 (4, "Россия")))
    cities = forms.TypedMultipleChoiceField(label="Выберите города",
                                            coerce=int,
                                            empty_value=None,
                                            choices=((1, "Москва"),
                                                     (2, "Воронеж"),
                                                     (3, "Курск"),
                                                     (4, "Томск")))