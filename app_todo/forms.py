from django.forms import ModelForm, TextInput, Textarea, CheckboxInput

from .models import TodoModel


class TodoForm(ModelForm):
    class Meta:
        model = TodoModel
        fields = ['title', 'content', 'important', 'is_done']
        widgets = {
            'title': TextInput(attrs={'class': 'form-control', 'placeholder': 'Название', 'required': 'required'}),
            'content': Textarea(attrs={'class': 'form-control', 'placeholder': 'Описание', 'rows': 2}),
            'important': CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_done': CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        labels = {
            'title': 'Название',
            'content': 'Описание',
            'important': 'Важная',
            'is_done': 'Завершена',
        }