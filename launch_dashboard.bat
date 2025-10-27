@echo off
echo Starting Django backend...
start cmd /k "cd /d C:\xampp\htdocs\inventory_app && python manage.py runserver"

timeout /t 3 >nul

echo Starting React frontend...
start cmd /k "cd /d C:\xampp\htdocs\inventory_app\frontend && npm start"