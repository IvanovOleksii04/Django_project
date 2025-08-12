from .models import Articles
from django.forms import ModelForm, TextInput, DateTimeInput, Textarea

# клас, що визначає поля, які відображатимуться у формі
class ArticlesForm(ModelForm):
    class Meta:
        model = Articles # об`єднання із БД
        fields = ['title', 'anons', 'full_text', 'date'] # поля форми

        # Віджети для стилізації полів
        widgets = {
            "title": TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Назва статті'
            }),
            "anons": TextInput(attrs={
                'class': "form-control",
                'placeholder': "Анонс статті"
            }),
            "date": DateTimeInput(attrs={
                'class': 'form-control',
                'placeholder': "Дата публікації",
                'type' : 'datetime-local' # Вибір дати та часу
            }),
            "full_text": Textarea(attrs={
                'class': 'form-control',
                'placeholder': "Текст статті"
            })
        }