import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ('store', '0006_alter_category_id_alter_contactmessage_id_and_more'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.CreateModel(
                    name='Order',
                    fields=[
                        ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                        ('order_number', models.CharField(max_length=30, unique=True)),
                        ('customer_name', models.CharField(max_length=100)),
                        ('customer_email', models.EmailField(max_length=254)),
                        ('customer_phone', models.CharField(max_length=30)),
                        ('shipping_address', models.TextField()),
                        ('payment_method', models.CharField(choices=[('cod', 'Cash on delivery'), ('online', 'Online payment')], default='cod', max_length=20)),
                        ('status', models.CharField(choices=[('pending', 'Pending'), ('paid', 'Paid'), ('shipped', 'Shipped'), ('cancelled', 'Cancelled')], default='pending', max_length=20)),
                        ('total', models.DecimalField(decimal_places=2, default=0, max_digits=10)),
                        ('created_at', models.DateTimeField(auto_now_add=True)),
                        ('user', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='orders', to=settings.AUTH_USER_MODEL)),
                    ],
                    options={
                        'db_table': 'store_order',
                        'ordering': ['-created_at'],
                    },
                ),
                migrations.CreateModel(
                    name='OrderItem',
                    fields=[
                        ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                        ('product_name', models.CharField(max_length=200)),
                        ('unit_price', models.DecimalField(decimal_places=2, max_digits=8)),
                        ('quantity', models.PositiveIntegerField()),
                        ('order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='orders.order')),
                        ('product', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='store.product')),
                    ],
                    options={
                        'db_table': 'store_orderitem',
                    },
                ),
            ],
        ),
    ]
