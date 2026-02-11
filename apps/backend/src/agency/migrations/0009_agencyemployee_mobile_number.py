# Migration: add mobile_number (unique), make email optional for add-employee flow

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("agency", "0008_agencyemployee_daily_rate"),
    ]

    operations = [
        # Add mobile_number: unique across all; nullable for existing rows
        migrations.AddField(
            model_name="agencyemployee",
            name="mobile_number",
            field=models.CharField(blank=True, max_length=20, null=True, unique=True),
        ),
        # Make email optional (for new employees we use mobile only)
        migrations.AlterField(
            model_name="agencyemployee",
            name="email",
            field=models.EmailField(blank=True, max_length=255, null=True),
        ),
    ]
