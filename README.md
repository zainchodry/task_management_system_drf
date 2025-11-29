# Task Management System (Django REST Framework)

A complete and scalable **Task Management System** built using **Django + Django REST Framework** with the following apps:

- **accounts** (User Authentication & Profile)
- **teams** (Team Creation & Member Management)
- **projects** (Project Management)
- **tasks** (Task Creation & Assignment)

This project uses **JWT Authentication** and supports role-based access.

---

# 🚀 Features

## 🔐 Accounts App
- Register
- Login (JWT)
- Logout
- User profile
- Update profile
- Change password

## 👥 Teams App
- Create team
- Update team
- Add / Remove members
- Delete team
- List all your teams
- Only owner can manage team

## 📁 Projects App
- Create project
- Update project
- Add members
- Delete project
- List user projects
- Only project owner can modify

## 📌 Tasks App
- Create task
- Assign task to user
- Set priority / due date
- Update task status
- Delete task
- Filter tasks by project/user/status

---

# 📂 Project Folder Structure

task_management_system/
│
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── teams/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── projects/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── tasks/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── task_management_system/
│   ├── settings.py
│   ├── urls.py
│
├── manage.py
├── requirements.txt
├── README.md

---

# ⚙️ Installation

## Clone Project
git clone https://github.com/zainchodry/task_management_system_drf.git

cd task_management_system_drf

## Create Virtual Environment
python -m venv venv
source venv/bin/activate

## Install Dependencies
pip install -r requirements.txt

## Apply Migrations
python manage.py makemigrations
python manage.py migrate

## Create Superuser
python manage.py createsuperuser

## Run Server
python manage.py runserver

---

# 🔐 Accounts API

POST /api/accounts/register/  
POST /api/accounts/login/  
POST /api/accounts/logout/  
GET /api/accounts/profile/  
PUT /api/accounts/profile/update/  
PUT /api/accounts/change-password/

---

# 👥 Teams API

POST /api/teams/create/  
GET /api/teams/list/  
PUT /api/teams/<id>/update/  
POST /api/teams/<id>/add-member/  
POST /api/teams/<id>/remove-member/  
DELETE /api/teams/<id>/delete/

---

# 📁 Projects API

POST /api/projects/create/  
GET /api/projects/list/  
PUT /api/projects/<id>/update/  
POST /api/projects/<id>/add-member/  
DELETE /api/projects/<id>/delete/

---

# 📝 Tasks API

POST /api/tasks/create/  
GET /api/tasks/list/  
GET /api/tasks/project/<id>/  
GET /api/tasks/user/<id>/  
PUT /api/tasks/<id>/update/  
DELETE /api/tasks/<id>/delete/
