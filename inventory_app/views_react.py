from django.shortcuts import render
import os
def react_index(request):
    # If you build the frontend (npm run build) and copy build/ into frontend/build,
    # configure your webserver (nginx) to serve it. This view tries to find the
    # built index.html for development convenience.
    root = os.path.join(os.path.dirname(__file__), '..', 'frontend', 'build')
    index = os.path.join(root, 'index.html')
    if os.path.exists(index):
        from django.http import HttpResponse
        with open(index, 'r', encoding='utf-8') as f:
            return HttpResponse(f.read())
    return render(request, 'inventory_app/react_dev_notice.html')
