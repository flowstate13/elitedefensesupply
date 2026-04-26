# Weapon Shop - Django Project

A Django web application for managing weapons inventory (rifles, pistols, shotguns, etc.) with full CRUD operations, authentication, search, pagination, and image upload functionality.

## Project Overview

This project was developed as part of a Django learning exercise, implementing:
- **MVT Architecture**: Model-View-Template pattern
- **CRUD Operations**: Create, Read, Update, Delete for weapons and categories
- **Authentication**: User registration, login, and logout
- **Search & Filtering**: Search weapons by name, manufacturer, caliber, or description
- **Pagination**: Display weapons in pages (6 per page)
- **Image Upload**: Upload weapon images
- **Bootstrap 5**: Modern, responsive UI design

## Features Implemented

### Mandatory Features (10 points)
✅ Two models with ForeignKey relation (Category → Weapon)
✅ 4 CRUD pages for weapons (List, Create, Detail, Update, Delete)
✅ SQLite3 database
✅ Django templates with HTML
✅ MVT structure
✅ Virtual environment (venv)

### Bonus Features (8+ points)
✅ Aesthetic homepage with hero section (+2 points)
✅ Authentication system (login/logout/signup) (+2 points)
✅ Multiple tables with relations (Category + Weapon) (+4 points)
✅ Search functionality (+1 point)
✅ Bootstrap 5 CSS framework (+2 points)
✅ Pagination (+1 point)
✅ Image upload for weapons (+1 point)

**Total: 18+ points (10 mandatory + 8+ bonus)**

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Navigate to the project directory**
   ```bash
   cd c:\Users\SBS\Desktop\Python
   ```

2. **Activate the virtual environment**
   ```bash
   venv\Scripts\activate
   ```

3. **Install dependencies** (already installed, but for reference)
   ```bash
   pip install django pillow
   ```

4. **Run migrations** (already done, but for reference)
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser for admin access**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to enter username, email, and password.

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Website: http://127.0.0.1:8000/
   - Admin Panel: http://127.0.0.1:8000/admin/

## Project Structure

```
Python/
├── venv/                          # Virtual environment
├── weapon_shop/                   # Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── weapons/                       # Main application
│   ├── migrations/                # Database migrations
│   ├── templates/weapons/         # HTML templates
│   │   ├── base.html              # Base template with Bootstrap
│   │   ├── home.html              # Homepage
│   │   ├── weapon_list.html       # List weapons with search & pagination
│   │   ├── weapon_detail.html     # Weapon details
│   │   ├── weapon_form.html       # Create/Edit weapon form
│   │   ├── weapon_confirm_delete.html  # Delete confirmation
│   │   ├── category_list.html     # List categories
│   │   ├── category_form.html     # Create category form
│   │   ├── login.html             # Login page
│   │   └── signup.html            # Registration page
│   ├── admin.py                   # Admin configuration
│   ├── forms.py                   # Django forms
│   ├── models.py                  # Database models
│   ├── urls.py                    # URL routing
│   └── views.py                   # View functions
├── static/                        # Static files (CSS, JS)
├── media/                         # Uploaded images
├── db.sqlite3                     # SQLite database
└── manage.py                      # Django management script
```

## Database Models

### Category
- `name`: Category name (unique)
- `description`: Category description
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### Weapon
- `name`: Weapon name
- `weapon_type`: Type (Rifle, Pistol, Shotgun, Other)
- `category`: Foreign key to Category
- `description`: Weapon description
- `price`: Price in USD
- `stock`: Available stock quantity
- `manufacturer`: Manufacturer name
- `caliber`: Caliber specification
- `image`: Image upload (optional)
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Usage Guide

### For Users (Non-Admin)
1. **Browse Weapons**: View all weapons on the homepage or weapons list page
2. **Search**: Use the search bar to find weapons by name, manufacturer, caliber, or description
3. **Filter**: Filter by category or weapon type
4. **View Details**: Click on any weapon to see full details
5. **Register**: Create an account to add/edit/delete weapons

### For Admin Users
1. **Access Admin Panel**: Go to http://127.0.0.1:8000/admin/
2. **Login**: Use your superuser credentials
3. **Manage Categories**: Add/edit/delete categories
4. **Manage Weapons**: Add/edit/delete weapons with full control
5. **View Users**: See all registered users

### Adding Weapons (Authenticated Users)
1. Login to your account
2. Click "Add Weapon" button
3. Fill in the form (all fields except image are required)
4. Upload an optional image
5. Click "Create Weapon"

## Technical Details

### Technologies Used
- **Framework**: Django 6.0.4
- **Database**: SQLite3
- **Frontend**: HTML5, Bootstrap 5.3.0, Bootstrap Icons
- **Image Processing**: Pillow 12.2.0
- **Python**: 3.13

### Key Features Implementation

#### MVT Architecture
- **Model**: `weapons/models.py` - Database schema
- **View**: `weapons/views.py` - Business logic
- **Template**: `weapons/templates/weapons/` - User interface

#### CRUD Operations
- **Create**: `weapon_create` view with form validation
- **Read**: `weapon_list` (with pagination) and `weapon_detail` views
- **Update**: `weapon_update` view with pre-filled form
- **Delete**: `weapon_delete` view with confirmation

#### Authentication
- Django's built-in authentication system
- Custom login/signup templates
- `@login_required` decorator for protected views

#### Search & Filtering
- Django Q objects for complex queries
- Multiple field search (name, manufacturer, caliber, description)
- Filter by category and weapon type

#### Pagination
- Django's `Paginator` class
- 6 weapons per page
- Maintains search/filter parameters across pages

#### Image Upload
- Django `ImageField` with Pillow
- Media file configuration in settings
- Automatic image resizing and storage

## Screenshots for Report

### Required Screenshots
1. **Homepage**: Hero section with latest weapons and categories
2. **Weapon List**: Grid view with search, filters, and pagination
3. **Weapon Detail**: Single weapon with all information
4. **Add Weapon Form**: Form to create new weapon
5. **Edit Weapon Form**: Pre-filled form to update weapon
6. **Delete Confirmation**: Warning before deletion
7. **Category List**: All categories with weapon counts
8. **Login Page**: User authentication
9. **Signup Page**: User registration
10. **Admin Panel**: Django admin interface

### How to Take Screenshots
1. Run the development server: `python manage.py runserver`
2. Open your browser and navigate to different pages
3. Use Windows Snipping Tool (Win+Shift+S) to capture screenshots
4. Save screenshots for your report

## Report Structure Guide

### 1. Introduction
- Present the weapon shop project
- Context: Learning Django through practical application
- Objectives: Master CRUD operations, understand MVT architecture

### 2. Étude conceptuelle
- **Use Case Diagram**: Show user interactions (browse, search, add, edit, delete)
- **Class Diagram**: Show Category and Weapon models with ForeignKey relation

### 3. Choix techniques
- **Django**: Python web framework for rapid development
- **SQLite3**: Lightweight database, perfect for learning
- **Python**: Programming language
- **HTML**: Markup language for templates
- **Bootstrap 5**: CSS framework for responsive design
- Explain why each technology was chosen

### 4. Architecture du projet
- **MVT Pattern**:
  - Model: Database schema (Category, Weapon)
  - View: Business logic (CRUD operations, search, pagination)
  - Template: User interface (HTML with Bootstrap)
- **Arborescence**: Include screenshot of project structure from VS Code

### 5. Interfaces
- Include screenshots of all implemented features
- Mandatory: List, Add, Edit, Delete pages
- Bonus: Login, Search, Pagination, Relations

### 6. Conclusion
- Summary of learning outcomes
- Challenges faced and solutions
- Future improvements

## Troubleshooting

### Common Issues

1. **Pillow not installed**
   ```bash
   pip install Pillow
   ```

2. **Static files not loading**
   - Ensure `static` directory exists
   - Check `STATICFILES_DIRS` in settings.py

3. **Images not uploading**
   - Ensure `media` directory exists
   - Check `MEDIA_URL` and `MEDIA_ROOT` in settings.py
   - Verify Pillow is installed

4. **Migration errors**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Port already in use**
   ```bash
   python manage.py runserver 8001
   ```

## Evaluation Preparation

### Soutenance Technique (First Evaluation - 10 points)
- Prepare to demonstrate:
  - CRUD operations (create, read, update, delete)
  - Database models and relations
  - MVT structure explanation
  - Virtual environment usage
  - Template usage

### Soutenance Technique Finale (Second Evaluation - 8 points)
- Demonstrate bonus features:
  - Authentication system
  - Search functionality
  - Pagination
  - Bootstrap styling
  - Image upload
  - Aesthetic homepage

### Rapport (Third Evaluation - 2 points)
- Submit code (ZIP or GitHub)
- Submit PDF report (10-15 pages)
- Include screenshots
- Explain technical choices

## Author

Developed as a Django learning project for the "Programmation Python Avancée" course.

## License

Educational project for academic purposes.
