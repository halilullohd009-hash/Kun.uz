from django.db import models


class BaseModel(models.Model):
    added_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(models.Model):
    name = models.CharField(max_length=200)
    order_num = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ("order_num",)
        verbose_name = "Bo'lim"
        verbose_name_plural = "Bo'limlar"


class News(BaseModel):
    STATUS = (
        ("pending", "Pending"),
        ("published", "Published"),
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, blank=True, null=True, related_name='news'
    )
    title = models.CharField(max_length=500)
    content = models.TextField()
    image = models.ImageField(upload_to='news/', blank=True, null=True)
    published_at = models.DateTimeField()
    status = models.CharField(max_length=100, choices=STATUS, default='pending')
    view_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ("-published_at",)
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"


class Comment(BaseModel):
    news = models.ForeignKey(News, on_delete=models.CASCADE, related_name='comments')
    f_name = models.CharField(max_length=100)
    text = models.TextField()

    def __str__(self):
        return f"{self.f_name} - {self.news.title}"

    class Meta:
        ordering = ("-added_at",)
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"