# City Numerology - Django Web Application

This is a Django web application that calculates numerological compatibility between birth dates and city names.

## Features

- Calculate numerological birth numbers from birth dates
- Check compatibility between birth numbers and city names
- Support for single date or two dates (for couples)
- Process single cities or upload files with multiple cities
- Download results as a text file
- Modern, responsive web interface

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations (if needed):
```bash
python manage.py migrate
```

3. Create a superuser (optional, for admin access):
```bash
python manage.py createsuperuser
```

4. Run the development server:
```bash
python manage.py runserver
```

5. Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

## Usage

1. **Select Mode**: Choose between single birth date or two birth dates (for couples)

2. **Enter Birth Date(s)**: 
   - Format: YYYY-MM-DD, DD.MM.YYYY, or DD/MM/YYYY
   - Example: 1990-01-15 or 15.01.1990

3. **Choose Input Method**:
   - **Single City**: Enter one city name
   - **File Upload**: Upload a text file with city names (one per line)

4. **Click "Рассчитать"** to calculate compatibility

5. **View Results**: Results are displayed in a table showing:
   - City name
   - Numerological sum
   - Compatibility status (✓ ПОДХОДИТ / ✗ НЕ ПОДХОДИТ)
   - Reason for compatibility

6. **Download Results**: Click "Сохранить результаты" to download suitable cities as a text file

## File Structure

```
.
├── city_numerology_project/    # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── numerology/                 # Main application
│   ├── __init__.py
│   ├── apps.py
│   ├── forms.py               # Django forms
│   ├── models.py              # Database models (if needed)
│   ├── urls.py                # URL routing
│   ├── utils.py               # Core numerology logic
│   ├── views.py               # View functions
│   └── templates/
│       └── numerology/
│           └── index.html     # Main template
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── README_DJANGO.md          # This file
```

## How It Works

### Numerological Birth Number
The birth number is calculated based on the day of the month:
- Days 1, 10, 19, 28 → Number 1
- Days 2, 11, 20, 29 → Number 2
- Days 3, 12, 21, 30 → Number 3
- Days 4, 13, 22, 31 → Number 4
- Days 5, 14, 23 → Number 5
- Days 6, 15, 24 → Number 6
- Days 7, 16, 25 → Number 7
- Days 8, 17, 26 → Number 8
- Days 9, 18, 27 → Number 9

### City Numerological Sum
Each letter in the city name is converted to a number (using Russian or English alphabet mapping), then the sum is reduced to a single digit (1-9).

### Compatibility Rules
Each birth number has:
- **Best matches**: Cities with matching numerological sum
- **Suitable matches**: Cities with compatible sums
- **Not suitable**: Cities with incompatible sums

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Admin Interface
Access the Django admin at:
```
http://127.0.0.1:8000/admin/
```

## Production Deployment

For production deployment:

1. Set `DEBUG = False` in `settings.py`
2. Set a secure `SECRET_KEY`
3. Configure `ALLOWED_HOSTS`
4. Set up a proper database (PostgreSQL recommended)
5. Configure static files serving
6. Use a production WSGI server (e.g., Gunicorn)
7. Set up a reverse proxy (e.g., Nginx)

## License

This project is provided as-is for educational purposes.
