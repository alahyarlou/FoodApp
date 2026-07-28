# 🍔 FoodApp - Django Food Ordering Website (Updating...)

A modern food application built with **Django** for learning and practicing backend development.
The project includes food management, categories, authentication, search, and a responsive user interface.

## 📸 Demo

![FoodApp Demo](static/images/demo.png)

## ✨ Features

- 🏠 Beautiful homepage with multiple sections
- 🍕 Food listing page
- 🔎 Search food by name, description, or category
- 📂 Food categories
- 🍽️ Food detail page
- ⭐ Food ratings
- 👤 User authentication
  - Register
  - Login
  - Logout

- 🖼️ Food image upload
- 🛠️ Django Admin management
- 📱 Responsive design for mobile and desktop

## 🛠️ Technologies

### Backend

- Python
- Django
- SQLite

### Frontend

- HTML5
- CSS3
- Django Templates
- Responsive Design

## 📁 Project Structure

```
foodapp/
│
├── account/
│   ├── views.py
│   └── urls.py
│
├── food/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── static/
│   ├── css/
│   └── images/
│
├── media/
│   └── food_images/
│
├── manage.py
└── requirements.txt
```

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/foodapp.git
```

Go to the project folder:

```bash
cd foodapp
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**Mac/Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create admin user

```bash
python manage.py createsuperuser
```

### 6. Run the server

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

## 🔐 Authentication

Users can:

- Create an account
- Login securely
- Browse food items
- Manage their profile (future feature)

## 🗃️ Main Models

### FoodItem

Stores:

- Food name
- Price
- Description
- Image
- Rating
- Category
- Creation date

### Category

Stores:

- Category name
- Image
- Description

## 🔮 Future Improvements

- 🛒 Shopping cart
- 💳 Online payment
- 📦 Order tracking
- ❤️ Favorite foods
- ⭐ User reviews
- 📧 Email notifications
- 🔔 Real-time order updates

## 👨‍💻 Author

Created by **Ali Alahyarlou**

Learning Django by building real-world projects.

## 📄 License

This project is for learning purposes.
