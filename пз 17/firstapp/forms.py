from django import forms

from .models import (AudioFile, Course, File, Image, Person, Student,
                     VideoFile)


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


class FileForm(forms.ModelForm):
    """Форма загрузки файлов PDF."""

    class Meta:
        model = File
        fields = '__all__'


class VideoForm(forms.ModelForm):
    """Форма загрузки видеофайлов (MP4)."""

    class Meta:
        model = VideoFile
        fields = '__all__'


class AudioForm(forms.ModelForm):
    """Форма загрузки аудиофайлов (MP3)."""

    class Meta:
        model = AudioFile
        fields = '__all__'
