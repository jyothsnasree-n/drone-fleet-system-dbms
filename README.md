# 🚁 Drone Fleet Management System

## 📌 Project Overview
The **Drone Fleet Management System** is a web-based application designed to manage and monitor a fleet of drones efficiently. The system allows administrators to register drones, schedule missions, monitor battery levels, manage restricted zones, and detect potential collision risks between drones.

This project demonstrates the integration of **database management, backend logic, and frontend design** using modern web technologies.

---

# 🛠 Technologies Used

## Backend
- Python
- Flask Framework

## Frontend
- HTML
- CSS
- JavaScript

## Database
- SQLite

## Development Environment
- VS Code

---

# 📂 Project Folder Structure

```
DroneFleetSystem/
│
├── app.py
├── requirements.txt
│
├── database/
│   └── schema.sql
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── drones.html
│   ├── missions.html
│   ├── battery.html
│   ├── nofly.html
│   └── collision.html
│
└── instance/
    └── dronefleet.db
```

---

# ✨ Features

## 🚁 Drone Management
- Add new drones
- View registered drones
- Delete drones
- Prevent duplicate drone IDs

## 📋 Mission Scheduling
- Create missions
- Assign drones to missions
- Prevent overlapping missions for the same drone

## 🔋 Battery Monitoring
- Track drone battery levels
- Display low battery alerts

## 🚫 No-Fly Zone Management
- Add restricted flight zones
- Store zone coordinates and radius

## ⚠ Collision Monitoring
- Log collision risks between drones
- Alert when drones are too close

## 📊 Analytics Dashboard
- Total drones
- Total missions
- Low battery alerts
- Collision risk alerts
- Visual analytics chart

## 🔐 Login Authentication
- Secure login system
- Session-based authentication
- Logout functionality

---

# 🗄 Database Tables

The system uses the following database tables:

- **drones**
- **missions**
- **battery_logs**
- **nofly_zones**
- **collision_logs**

These tables maintain relationships between drones, missions, and operational logs.

---

# ⚙ How to Run the Project

## 1️⃣ Clone the repository

```
git clone https://github.com/yourusername/DroneFleetSystem.git
```

## 2️⃣ Navigate to the project folder

```
cd DroneFleetSystem
```

## 3️⃣ Activate virtual environment

```
venv\Scripts\activate
```

## 4️⃣ Run the application

```
python app.py
```

## 5️⃣ Open the application

```
http://127.0.0.1:5000
```

---

# 🔑 Login Credentials

```
Username: admin
Password: admin123
```

---

# 📊 System Architecture

The project follows a **three-layer architecture**:

1. **Presentation Layer**
   - HTML
   - CSS
   - JavaScript

2. **Application Layer**
   - Flask backend logic

3. **Data Layer**
   - SQLite database

---

# 🚀 Future Enhancements

- Real-time drone tracking
- GPS integration
- AI-based collision prediction
- Mobile application support
- Cloud database integration
- Multi-user role management

---

# 📷 Screenshots

Include screenshots of:
- Login Page
- Dashboard
- Drone Management
- Mission Scheduling
- Battery Monitoring
- No-Fly Zones
- Collision Monitoring

---

# 👩‍💻 Author

**Jyothsna**  
B.Tech Computer Science  
Drone Fleet Management System Project

---

# 📜 License

This project is developed for **educational and academic purposes**.
