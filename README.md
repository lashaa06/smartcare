# SmartCare – AI Powered Smart Patient Queue & Appointment System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-WebApp-black)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![Render](https://img.shields.io/badge/Deployment-Render-purple)

---

## Project Description

SmartCare is an AI-powered patient queue and appointment booking system developed using Flask, Python, SQLite, HTML, CSS, and Chart.js.

The application enables patients to register, log in, book appointments, and monitor queue status in real time. Administrators can manage appointments, monitor users, and analyze workflow through an interactive dashboard.

The system demonstrates Agentic AI concepts through intelligent workflow automation, queue estimation, and dashboard analytics.

---

## Features

- Patient Registration and Login
- Admin Authentication
- Appointment Booking
- Queue Tracking
- AI Wait Time Estimation
- Interactive Dashboard
- Analytics Charts
- Responsive User Interface
- Cloud Deployment

---

## High Level Architecture

![Architecture Diagram](architecture.png)

---

## Technology Stack

| Technology | Usage |
|---|---|
| Python 3.11 | Backend Development |
| Flask | Web Framework |
| SQLite | Database |
| HTML/CSS | Frontend |
| Chart.js | Dashboard Analytics |
| Render | Deployment |
| GitHub | Version Control |

---

## Installation and Setup

### 1. Clone Repository

```bash
git clone https://github.com/lashaa06/smartcare.git
cd smartcare
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

#### Windows

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run Application

```bash
python app.py
```

---

### 5. Open Browser

```text
http://127.0.0.1:5000
```

---

## Usage Flow

### Patient

1. Register account
2. Login
3. Book appointment
4. Track queue status
5. View dashboard

---

### Admin

#### Admin Credentials

```text
Username: admin
Password: admin123
```

1. Login as administrator
2. Monitor users
3. Track appointments
4. View analytics dashboard

---

## Sample Output

| Doctor | Queue | Wait Time |
|---|---|---|
| Dr. John | #1 | 10 mins |
| Dr. Priya | #2 | 20 mins |

---

## Agentic AI Usage

The SmartCare system incorporates Agentic AI concepts through autonomous modules that manage authentication, appointment booking, queue prediction, and dashboard analytics.

---

## Deployment

The application is deployed using Render cloud platform.

Live Demo:

```text
https://smartcare.onrender.com
```

---

## Screenshots

### Home Page
(Add screenshot here)

### Dashboard
(Add screenshot here)

### Admin Dashboard
(Add screenshot here)

---

## Project Structure

```text
smartcare/
│
├── static/
├── templates/
├── app.py
├── requirements.txt
├── render.yaml
└── README.md
```

---

## Contributors

- Magheilashaa Selvakumar
- Aadvika S
- Saaral
- Megha V

---

## License

This project was developed for educational and academic purposes.

---

## Future Enhancements

- AI Chatbot Integration
- Real-Time Doctor Availability
- Email and SMS Notifications
- Video Consultation
- Mobile Application Version
