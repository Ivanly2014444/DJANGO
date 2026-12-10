from django.db import models

class Blog(models.Model):
    name = models.CharField(max_length=150, verbose_name="Заголовок")
    overview = models.TextField(blank=True, null=True, verbose_name="Содержимое")
    img = models.ImageField(
        upload_to="blog/image", verbose_name="Изображение", blank=True, null=True
    )
    created_at = models.DateTimeField(
        auto_now_add=True, blank=True, null=True, verbose_name="Дата создания"
    )
    updated_at = models.DateTimeField(
        auto_now=True, blank=True, null=True, verbose_name="Дата последнего изменения"
    )
    publication_add = models.BooleanField(default=True,verbose_name="добавление публикации")
    quantity_views = models.IntegerField(default=0,verbose_name="количество просмотров")

    class Meta:
        verbose_name = "статья"
        verbose_name_plural = "статьи"
        ordering = ["name"]

    def __str__(self):
        return self.name
