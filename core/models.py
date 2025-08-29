from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название бренда")
    icon = models.ImageField(upload_to='brands/', verbose_name="Иконка бренда")

    class Meta:
        verbose_name = "Бренд"
        verbose_name_plural = "Бренды"

    def __str__(self):
        return self.name

class Material(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название материала")
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='materials')

    class Meta:
        verbose_name = "Материал"
        verbose_name_plural = "Материалы"

    def __str__(self):
        return self.name

class Item(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название изделия")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    # Добавляем новое поле для фотографий
    photo = models.ImageField(upload_to='items/', verbose_name="Фото изделия", null=True, blank=True)
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='items')
    
    class Meta:
        verbose_name = "Изделие"
        verbose_name_plural = "Изделия"

    def __str__(self):
        return self.name