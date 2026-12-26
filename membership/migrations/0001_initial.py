from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [migrations.CreateModel(name="MembershipPlan", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("name", models.CharField(max_length=100, unique=True)), ("description", models.TextField(blank=True)), ("duration_days", models.PositiveIntegerField(default=30)), ("price", models.DecimalField(decimal_places=2, default=0, max_digits=9)), ("is_active", models.BooleanField(default=True))])]
