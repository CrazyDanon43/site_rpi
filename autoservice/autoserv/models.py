from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model


class PublishedService(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=Service.Status.PUBLISHED)

class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name='Название категории')
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name='URL')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def get_absolute_url(self):
        return reverse('category_services', kwargs={'cat_slug': self.slug})

    def __str__(self):
        return self.name

class Tag(models.Model):
    tag = models.CharField(max_length=100, db_index=True, verbose_name='Тег')
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name='URL')

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'

    def get_absolute_url(self):
        return reverse('tag_services', kwargs={'tag_slug': self.slug})

    def __str__(self):
        return self.tag



class Service(models.Model):
    class Status(models.IntegerChoices):
        DRAFT = 0, 'Черновик'
        PUBLISHED = 1, 'Опубликовано'

    author = models.ForeignKey(
        get_user_model(),
        on_delete=models.SET_NULL,
        related_name='services',
        null=True,
        default=None,
        verbose_name='Автор'
    )
    title = models.CharField(max_length=255, verbose_name='Название услуги')
    slug = models.SlugField(max_length=255, unique=True, db_index=True, verbose_name='URL')
    content = models.TextField(blank=True, verbose_name='Описание')
    time_create = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')
    time_update = models.DateTimeField(auto_now=True, verbose_name='Время изменения')
    photo = models.ImageField(upload_to="photos/", default=None, blank=True, null=True, verbose_name="Фото")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Цена (₽)')
    is_published = models.BooleanField(
        choices=tuple(map(lambda x: (bool(x[0]), x[1]), Status.choices)),
        default=Status.DRAFT,
        verbose_name='Статус'
    )

    cat = models.ForeignKey(
        'Category', on_delete=models.PROTECT, related_name='services', verbose_name='Категория'
    )
    tags = models.ManyToManyField('Tag', blank=True, related_name='services', verbose_name='Теги')

    objects = models.Manager()
    published = PublishedService()

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'
        ordering = ['-time_create']
        indexes = [models.Index(fields=['-time_create'])]
        permissions = [
            ('can_publish_service', 'Может публиковать услуги'),
            ('can_view_reports', 'Может просматривать отчёты'),
        ]

    def get_absolute_url(self):
        return reverse('service', kwargs={'service_slug': self.slug})

    def __str__(self):
        return self.title

class ServiceDetail(models.Model):
    service = models.OneToOneField(
        Service,
        on_delete=models.CASCADE,
        related_name='detail',
        verbose_name='Услуга'
    )
    duration = models.PositiveIntegerField(
        default=1,
        verbose_name='Длительность (часы)'
    )
    special_offer = models.CharField(
        max_length=255,
        blank=True,
        verbose_name='Специальное предложение'
    )

    class Meta:
        verbose_name = 'Детали услуги'
        verbose_name_plural = 'Детали услуг'

    def __str__(self):
        return f'Детали: {self.service.title}'