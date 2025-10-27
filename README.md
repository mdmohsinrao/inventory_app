Inventory App (Django + SQLite) - Combined with Smart Dashboard
==================================================================
What is included:
- A complete Django project (minimal) with app 'inventory_app' providing:
  - Suppliers, Materials, Purchase Orders, Inventory Logs
  - Smart Dashboard (server-rendered and /api/summary/ for chart data)
  - Export materials CSV
How to run locally:
1. Create a Python virtualenv and activate it.
   python -m venv venv && source venv/bin/activate  (Windows: venv\Scripts\activate)
2. Install requirements:
   pip install -r requirements.txt
3. Run migrations and create a superuser:
   python manage.py migrate
   python manage.py createsuperuser
4. Run development server:
   python manage.py runserver
5. Open http://127.0.0.1:8000/ in your browser (dashboard at /dashboard/)
Notes:
- This is a starting point. Replace SECRET_KEY before using in production and set DEBUG=False.
- Database used: SQLite (db.sqlite3). For production, switch to Postgres or MySQL.

---
React frontend
--------------
A React single-page app is included in the `frontend/` folder. To run locally in development:
  cd frontend
  npm install
  npm start

To build for production and serve with nginx (as provided Dockerfile):
  cd frontend
  npm install
  npm run build

Docker (backend + frontend)
--------------------------
The repository includes a Dockerfile for the backend and a Dockerfile for the frontend build (served by nginx).
To run both services with docker-compose:
  docker-compose build
  docker-compose up
Backend will be available at http://localhost:8000
Frontend will be available at http://localhost:3000
