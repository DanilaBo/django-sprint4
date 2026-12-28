from django.contrib.auth import get_user_model
from django.db import models

from core.constants import FIELDS_MAX_LENGTH, STR_LENGTH
from core.models import PublishedAndCreatedAt

User = get_user_model()


class Category(PublishedAndCreatedAt):
    title = models.CharField('Р—Р°РіРѕР»РѕРІРѕРє', max_length=FIELDS_MAX_LENGTH)
    description = models.TextField('РћРїРёСЃР°РЅРёРµ')
    slug = models.SlugField(
        'РРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ',
        help_text='РРґРµРЅС‚РёС„РёРєР°С‚РѕСЂ СЃС‚СЂР°РЅРёС†С‹ РґР»СЏ URL; СЂР°Р·СЂРµС€РµРЅС‹ СЃРёРјРІРѕР»С‹ '
                  'Р»Р°С‚РёРЅРёС†С‹, С†РёС„СЂС‹, РґРµС„РёСЃ Рё РїРѕРґС‡С‘СЂРєРёРІР°РЅРёРµ.',
        unique=True
    )

    class Meta(PublishedAndCreatedAt.Meta):
        verbose_name = 'РєР°С‚РµРіРѕСЂРёСЏ'
        verbose_name_plural = 'РљР°С‚РµРіРѕСЂРёРё'

    def __str__(self) -> str:
        return self.title[:STR_LENGTH]


class Location(PublishedAndCreatedAt):
    name = models.CharField('РќР°Р·РІР°РЅРёРµ РјРµСЃС‚Р°', max_length=FIELDS_MAX_LENGTH)

    class Meta(PublishedAndCreatedAt.Meta):
        verbose_name = 'РјРµСЃС‚РѕРїРѕР»РѕР¶РµРЅРёРµ'
        verbose_name_plural = 'РњРµСЃС‚РѕРїРѕР»РѕР¶РµРЅРёСЏ'

    def __str__(self) -> str:
        return self.name[:STR_LENGTH]


class Post(PublishedAndCreatedAt):
    image = models.ImageField(upload_to='posts_images/', blank=True, null=True)
    title = models.CharField('Р—Р°РіРѕР»РѕРІРѕРє', max_length=FIELDS_MAX_LENGTH)
    text = models.TextField('РўРµРєСЃС‚')
    pub_date = models.DateTimeField(
        'Р”Р°С‚Р° Рё РІСЂРµРјСЏ РїСѓР±Р»РёРєР°С†РёРё',
        help_text='Р•СЃР»Рё СѓСЃС‚Р°РЅРѕРІРёС‚СЊ РґР°С‚Сѓ Рё РІСЂРµРјСЏ РІ Р±СѓРґСѓС‰РµРј вЂ” '
                  'РјРѕР¶РЅРѕ РґРµР»Р°С‚СЊ РѕС‚Р»РѕР¶РµРЅРЅС‹Рµ РїСѓР±Р»РёРєР°С†РёРё.'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='РђРІС‚РѕСЂ РїСѓР±Р»РёРєР°С†РёРё',
    )
    location = models.ForeignKey(
        Location,
        blank=True, null=True,
        on_delete=models.SET_NULL,
        verbose_name='РњРµСЃС‚РѕРїРѕР»РѕР¶РµРЅРёРµ'
    )
    category = models.ForeignKey(
        Category, null=True,
        on_delete=models.SET_NULL,
        verbose_name='РљР°С‚РµРіРѕСЂРёСЏ'
    )

    class Meta:
        default_related_name = 'posts'
        verbose_name = 'РїСѓР±Р»РёРєР°С†РёСЏ'
        verbose_name_plural = 'РџСѓР±Р»РёРєР°С†РёРё'
        ordering = ('-pub_date', )

    def __str__(self) -> str:
        return self.title[:STR_LENGTH]


class Comment(models.Model):
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE, related_name='comments'
    )
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='comments'
    )
    text = models.TextField('РљРѕРјРјРµРЅС‚Р°СЂРёР№')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

