from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    name = models.CharField(max_length=255, verbose_name='Kurs nomi')
    description = models.TextField(null=True, blank=True, verbose_name='Tavsif')
    poster = models.ImageField(upload_to='course/images/', null=True, blank=True, verbose_name='Rasm')
    created = models.DateTimeField( verbose_name='Yaratilgan')

    class Meta:
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'
        ordering = ['-created']

    def __str__(self):
        return self.name


class Student(models.Model):
    full_name = models.CharField(max_length=255, verbose_name='To\'liq ismi')
    age = models.PositiveSmallIntegerField(null=True, blank=True, verbose_name='Yoshi')
    email = models.EmailField(null=True, blank=True, verbose_name='Email')
    photo = models.ImageField(upload_to='students/', null=True, blank=True, verbose_name='Rasmi')
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students',
        verbose_name='Kursi'
    )

    class Meta:
        verbose_name = 'Student'
        verbose_name_plural = 'Studentlar'
        ordering = ['full_name']
        permissions = [
            ("can_transfer_student", "Talabani boshqa guruhga ko'chirish huquqi"),
            ("can_give_certificate", "Talabaga sertifikat topshirish huquqi"),
        ]

    def __str__(self):
        return self.full_name



class Comment(models.Model):
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    cinema   = models.ForeignKey(Course,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return self.text