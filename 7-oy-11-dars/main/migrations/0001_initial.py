from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Course',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=255, verbose_name='Kurs nomi')),
                ('description', models.TextField(blank=True, null=True, verbose_name='Tavsif')),
                ('poster', models.ImageField(blank=True, null=True, upload_to='course/images/', verbose_name='Rasm')),
                ('created', models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan')),
            ],
            options={
                'verbose_name': 'Kurs',
                'verbose_name_plural': 'Kurslar',
                'ordering': ['-created'],
            },
        ),
        migrations.CreateModel(
            name='Student',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('full_name', models.CharField(max_length=255, verbose_name="To'liq ismi")),
                ('age', models.PositiveSmallIntegerField(blank=True, null=True, verbose_name='Yoshi')),
                ('email', models.EmailField(blank=True, null=True, verbose_name='Email')),
                ('photo', models.ImageField(blank=True, null=True, upload_to='students/', verbose_name='Rasmi')),
                ('course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='students', to='main.course', verbose_name='Kursi')),
            ],
            options={
                'verbose_name': 'Student',
                'verbose_name_plural': 'Studentlar',
                'ordering': ['full_name'],
            },
        ),
    ]
