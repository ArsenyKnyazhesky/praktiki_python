from django import forms

from .models import Course, Image, Person, Student


class UserForm(forms.ModelForm):
    """Форма ввода сведений о клиенте."""

    class Meta:
        model = Person
        fields = ['name', 'age']


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['name']


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'courses']
        widgets = {'courses': forms.CheckboxSelectMultiple}


class ImageForm(forms.ModelForm):
    """Форма загрузки изображений."""

    class Meta:
        model = Image
        fields = '__all__'
