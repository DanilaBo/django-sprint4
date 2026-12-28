from django import forms
from .models import Comment, Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'text', 'category', 'location', 'image', 'pub_date')
        widgets = {
            'pub_date': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }
        labels = {
            'title': 'Заголовок',
            'text': 'Текст',
            'category': 'Категория',
            'location': 'Местоположение',
            'image': 'Картинка',
            'pub_date': 'Дата и время публикации',
        }
        help_texts = {
            'pub_date': (
                'Если установить дату и время в будущем — '
                'можно делать отложенные публикации.'
            ),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': 'Комментарий'}