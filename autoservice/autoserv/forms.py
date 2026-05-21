from django import forms
from .models import Category, Tag, Service
from django.core.validators import MinLengthValidator, MaxLengthValidator

class AddServiceForm(forms.ModelForm):
    photo = forms.ImageField(required=False, label="Фото")
    cat = forms.ModelChoiceField(queryset=Category.objects.all(),
                                 empty_label="Категория не выбрана", label="Категория")
    tags = forms.ModelMultipleChoiceField(queryset=Tag.objects.all(), required=False, label="Теги")

    class Meta:
        model = Service
        fields = ['title', 'slug', 'content', 'photo', 'is_published', 'cat', 'tags']

    slug = forms.SlugField(max_length=255, label="URL",
                           validators=[MinLengthValidator(5), MaxLengthValidator(100)])

    def clean_title(self):
        title = self.cleaned_data['title']
        ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя- 0123456789"
        if not set(title).issubset(ALLOWED_CHARS):
            raise forms.ValidationError("Допустимы только русские буквы, пробел и дефис")
        return title

