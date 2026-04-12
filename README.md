Product Management and Billing System

-Developer : Elsa Mathew

Description :

The Product Management and Billing System is a web-based application developed using Django that streamlines product handling, inventory tracking, and billing operations. The system is designed with role-based access control, allowing Admins, Managers, and Staff to perform specific tasks efficiently.

    Users :
            1.	Admin (Superuser)
                •	Full control over the system
                •	Manages users, products, categories and overall monitoring
            2.	Manager
                •	Responsible for inventory management
                •	Monitors stock levels and updates quantities
                •	Track billing history
            3.	Staff
                •	Handles billing and invoicing

Technology Stack :

Backend
    •	Framework: Django
    •	Language: Python
    •	Architecture: MVT (Model-View-Template)
    •	ORM: Django ORM for database operations

Frontend
    •	HTML – Structure of web pages
    •	CSS3 – Styling and layout design

Database
    •	SQLite3

Development Tools
    •	IDE: Visual Studio Code
    •	Version Control: Git

WorkFlow 

        ┌───────────────┐
        │     LOGIN     │
        └──────┬────────┘
               │
        ┌──────▼────────┐
        │  USER ROLE    │
        │ (Admin/Manager/Staff)
        └──────┬────────┘
               │
   ┌───────────┼────────────┐
   │           │            │
   ▼           ▼            ▼

ADMIN      MANAGER       STAFF
   │           │            │
   │           │            │
User Mgmt   Inventory     Billing
Product Mgmt   Mgmt        Module
Inventory Mgmt   │          │
View Bill History │         │
   │              ▼         ▼
   │        Stock Update  Add to Cart
   │              │         │
   │              ▼         ▼
   │        Low/Out Stock  Checkout
   │              │         │
   │              └────┬────┘
   │                   ▼
   │             Generate Bill
   │                   │
   │                   ▼
   │                Invoice
   │                   │
   └──────────────► Billing History
        

Usecase / How to run the program:

If you want to run the code you will need to do the following steps:

    . Open terminal in project directory
    . Create virtual environment
    . Initialize git and connect to repo
    . Move to project folder (command : cd config)
    . Run the following command : python manage.py runserver
IMPORTANT STEPS:

. Make sure you have installed python (version : 3.x )
. open terminal in your system 
. create a directory (mkdir product-management-and-billing-system)
. Initialize a virtual environment
. Inside this directory install python framework django (pip install django)
. Create a project folder (django-admin startproject config)
. Change directory to config (cd config)
. Create apps (
    python manage.py startapp accounts,
    python manage.py startapp products,
    python manage.py startapp inventory,
    python manage.py startapp billing,
    )
. Open VS code (code .)
. Implement the code and run
Conclusion :

 This project demonstrates the implementation of a complete business workflow system by integrating product management, inventory control, and billing into a single platform. It provides a practical solution for small to medium-scale operations and serves as a strong foundation for further enhancements such as analytics, reporting, and deployment.
