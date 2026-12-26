from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="GymClass", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("name", models.CharField(max_length=120)), ("description", models.TextField(blank=True)), ("capacity", models.PositiveIntegerField(default=10)), ("starts_at", models.DateTimeField()), ("ends_at", models.DateTimeField()), ("is_active", models.BooleanField(default=True))])]
