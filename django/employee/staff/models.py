from django.db import models

class Employee(models.Model):
    POSITION_CHOICES = [
        ('manager', 'Менеджер'),
        ('programmer', 'Программист'),
        ('designer', 'Дизайнер'),
        ('analyst', 'Аналитик'),
    ]
    
    employee_id = models.CharField(max_length=10, unique=True, verbose_name='Табельный номер')
    full_name = models.CharField(max_length=200, verbose_name='ФИО')
    email = models.EmailField(verbose_name='Email')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    position = models.CharField(max_length=20, choices=POSITION_CHOICES, verbose_name='Должность')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.employee_id} - {self.full_name}"