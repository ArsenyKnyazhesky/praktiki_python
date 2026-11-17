from datetime import date

from django import forms

from .models import Author


# Форма для добавления в БД новых авторов (на основе forms.Form)
class Form_add_author(forms.Form):
    first_name = forms.CharField(label="Имя автора")
    last_name = forms.CharField(label="Фамилия автора")
    date_of_birth = forms.DateField(
        label="Дата рождения",
        initial=format(date.today()),
        widget=forms.widgets.DateInput(attrs={'type': 'date'}))
    about = forms.CharField(label="Сведения об авторе",
                            widget=forms.Textarea)
    photo = forms.ImageField(label="Фото автора")


# Форма для редактирования сведений об авторе (на основе ModelForm)
class AuthorModelForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['first_name', 'last_name', 'date_of_birth', 'about', 'photo']
        labels = {
            'first_name': 'Имя автора',
            'last_name': 'Фамилия автора',
            'date_of_birth': 'Дата рождения',
            'about': 'Сведения об авторе',
            'photo': 'Фото автора',
        }
        widgets = {
            'date_of_birth': forms.widgets.DateInput(attrs={'type': 'date'}),
            'about': forms.Textarea(attrs={'rows': 4}),
        }
