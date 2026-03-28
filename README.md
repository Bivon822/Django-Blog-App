# Django Blog Application

## Overview

The **Django Blog Application** is a dynamic web platform that allows users to create, read, update, and delete blog posts. The system is built using the **Django web framework** and follows the **Model-View-Template (MVT)** architecture.

It is designed to demonstrate practical skills in **Python, Django, database management, authentication, and responsive web design**.

This project is part of my portfolio to showcase my **backend and full-stack development skills**.

---

## Features

* User registration and authentication
* Create, edit, and delete blog posts
* View posts by different authors
* Comment system for posts
* Responsive user interface
* Secure login and logout system
* Admin dashboard for managing posts and users
* Post detail pages with full content display

---

## Technologies Used

| Technology          | Purpose               |
| ------------------- | --------------------- |
| Python              | Backend programming   |
| Django              | Web framework         |
| SQLite / PostgreSQL | Database              |
| HTML5               | Page structure        |
| CSS3                | Styling               |
| Bootstrap           | Responsive design     |
| JavaScript          | Frontend interactions |

---

## Project Structure

```
django-blog/
│
├── blogproject/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── blog/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── templates/
├── static/
├── manage.py
└── requirements.txt
```

---

## Installation Guide

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/django-blog.git
cd django-blog
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run migrations

```bash
python manage.py migrate
```

---

### 5. Create a superuser (Admin)

```bash
python manage.py createsuperuser
```

---

### 6. Run the development server

```bash
python manage.py runserver
```

Open the browser and visit:

```
http://127.0.0.1:8000
```

Admin panel:

```
http://127.0.0.1:8000/admin
```

---

## Screenshots

## Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Login Page
![Login Page](screenshots/login.png)

### Reset Password Page
![Reset Password Page](screenshots/reset_password.png)


### Create Post
![Create Post](screenshots/create_post.png)

### Blog Post
![Blog Post](screenshots/blog_post.png)

### User Profile
![User Profile](screenshots/user_profile.png)

### Admin Dashboard
![Admin Page](screenshots/admin.png)



## Future Improvements

* Add notifications and reactions to posts
* Add categories and tags
* Implement search functionality
* Add user profile pages
* Add REST API using Django REST Framework
* Deploy the application (Heroku / Render / VPS)

---

## Author

**Bivon Momanyi**
Full Stack Developer | IT Graduate

* GitHub: [https://github.com/Bivon822](https://github.com/Bivon822)
* Email: [bivonmomanyi03@gmail.com.com](mailto:bivonmomanyi03@gmail.com)

---

## License

This project is open-source and available under the **MIT License**.

