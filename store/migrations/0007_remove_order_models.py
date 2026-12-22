from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ('orders', '0001_initial'),
        ('store', '0006_alter_category_id_alter_contactmessage_id_and_more'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.DeleteModel(name='OrderItem'),
                migrations.DeleteModel(name='Order'),
            ],
        ),
    ]
