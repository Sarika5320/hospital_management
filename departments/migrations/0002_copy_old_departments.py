from django.db import migrations

def copy_departments(apps, schema_editor):
    OldDepartment = apps.get_model('doctors', 'Department')
    NewDepartment = apps.get_model('departments', 'Department')

    for old in OldDepartment.objects.all():
        NewDepartment.objects.create(
            id=old.id,
            name=old.name,
            description=old.description,
            icon=old.icon,
            is_active=old.is_active
        )

class Migration(migrations.Migration):

    dependencies = [
        ('departments', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(copy_departments),
    ]