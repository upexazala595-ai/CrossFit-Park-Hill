from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="TrainerProfile", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("name", models.CharField(max_length=150)), ("bio", models.TextField(blank=True)), ("specialties", models.CharField(blank=True, max_length=255)), ("is_active", models.BooleanField(default=True))])]
