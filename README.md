E-Commerce Django Project (minimal)
Files created: Django project 'shopproject' and app 'store'.
How to run (locally):
1. Create virtualenv: python -m venv venv && source venv/bin/activate (or venv\Scripts\activate on Windows)
2. Install requirements: pip install -r requirements.txt
3. Run migrations: python manage.py migrate
4. Create superuser to add products: python manage.py createsuperuser
5. Run server: python manage.py runserver
6. Visit: http://127.0.0.1:8000/
Notes:
- Razorpay/PhonePe integration is simulated: add your own keys in settings.py (RAZORPAY_KEY_ID) and templates when you integrate for real.
- Invoice download returns an HTML file. You can convert it to PDF using your preferred tool.
