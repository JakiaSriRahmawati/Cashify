from django.contrib import admin
from .models import(
    Category,
    Product,
    Transaction,
    TransactionDetail,
    Payment
)

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Transaction)
admin.site.register(TransactionDetail)
admin.site.register(Payment)