from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse
from .models import Supplier, Material, PurchaseOrder, InventoryLog
from django.contrib.auth.decorators import login_required
import csv

def home(request):
    return redirect('dashboard')

def suppliers_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'inventory_app/suppliers_list.html', {'suppliers': suppliers})

def materials_list(request):
    materials = Material.objects.select_related('supplier').all()
    return render(request, 'inventory_app/materials_list.html', {'materials': materials})

def create_po(request):
    if request.method == 'POST':
        po_number = request.POST.get('po_number')
        supplier_id = request.POST.get('supplier')
        supplier = get_object_or_404(Supplier, id=supplier_id)
        po = PurchaseOrder.objects.create(po_number=po_number, supplier=supplier, created_by=request.user if request.user.is_authenticated else None)
        return redirect('materials_list')
    suppliers = Supplier.objects.all()
    return render(request, 'inventory_app/create_po.html', {'suppliers': suppliers})

def inventory_logs(request):
    logs = InventoryLog.objects.select_related('material').all().order_by('-created_at')[:200]
    return render(request, 'inventory_app/inventory_logs.html', {'logs': logs})

def dashboard(request):
    # server-rendered dashboard page
    total_suppliers = Supplier.objects.count()
    total_materials = Material.objects.count()
    low_stock = Material.objects.filter(quantity__lte=models.F('reorder_level')).count() if Material.objects.exists() else 0
    pending_pos = PurchaseOrder.objects.filter(approved=False).count()
    context = {
        'total_suppliers': total_suppliers,
        'total_materials': total_materials,
        'low_stock': low_stock,
        'pending_pos': pending_pos
    }
    return render(request, 'inventory_app/dashboard.html', context)

def api_summary(request):
    total_suppliers = Supplier.objects.count()
    total_materials = Material.objects.count()
    low_stock = Material.objects.filter(quantity__lte=models.F('reorder_level')).count() if Material.objects.exists() else 0
    pending_pos = PurchaseOrder.objects.filter(approved=False).count()
    data = {
        'total_suppliers': total_suppliers,
        'total_materials': total_materials,
        'low_stock': low_stock,
        'pending_pos': pending_pos
    }
    return JsonResponse({'success': True, 'data': data})

def export_materials_csv(request):
    materials = Material.objects.select_related('supplier').all()
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="materials.csv"'
    writer = csv.writer(response)
    writer.writerow(['SKU','Name','Supplier','Quantity','Reorder Level'])
    for m in materials:
        writer.writerow([m.sku, m.name, m.supplier.name if m.supplier else '', m.quantity, m.reorder_level])
    return response
