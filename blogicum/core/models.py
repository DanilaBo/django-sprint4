from django.db import models


class PublishedAndCreatedAt(models.Model):
    is_published = models.BooleanField(
        'РћРїСѓР±Р»РёРєРѕРІР°РЅРѕ',
        default=True,
        help_text='РЎРЅРёРјРёС‚Рµ РіР°Р»РѕС‡РєСѓ, С‡С‚РѕР±С‹ СЃРєСЂС‹С‚СЊ РїСѓР±Р»РёРєР°С†РёСЋ.'
    )
    created_at = models.DateTimeField('Р”РѕР±Р°РІР»РµРЅРѕ', auto_now_add=True,)

    class Meta:
        abstract = True
        ordering = ('created_at', )


