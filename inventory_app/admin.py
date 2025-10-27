from django.contrib import admin
from .models import Supplier, Material, PurchaseOrder, InventoryLog
admin.site.register(Supplier)
admin.site.register(Material)
admin.site.register(PurchaseOrder)
admin.site.register(InventoryLog)
