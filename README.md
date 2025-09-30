# Firestore CRUD App (Mini Project)

This is a **Flask web application** that demonstrates how to perform **CRUD operations** (Create, Read, Update, Delete) with **Google Cloud Firestore**.  
It was developed as part of my **Cloud Computing training** and deployed on **Google Cloud App Engine** when my GCP account was active.  

---

## Features
- Add new users with name and email  
- Retrieve user details by ID  
- Update user information  
- Delete users from Firestore  

---

## Tech Stack
- **Python (Flask)** – Web framework  
- **Google Cloud Firestore** – NoSQL real-time database  
- **Google App Engine** – Deployment platform  

---

## Project Structure
my-app/
├── main.py # Flask app with CRUD routes
├── requirements.txt # Dependencies
├── app.yaml # GCP deployment config
└── .gcloudignore # Files ignored during deployment

yaml

---

##  Setup Instructions

1. Clone the repo:  
   ```bash
   git clone https://github.com/<your-username>/firestore-crud-app.git
   cd firestore-crud-app

2. Install dependencies:

pip install -r requirements.txt

3. Enable Firestore & create a service account in Google Cloud.
Download the JSON key file and set the environment variable:

export GOOGLE_APPLICATION_CREDENTIALS="path/to/serviceAccount.json"

4. Run the app locally:

python main.py

---

##  API Endpoints
| Method | Endpoint      | Description               |
|--------|---------------|---------------------------|
| POST   | `/add`        | Add a new user            |
| GET    | `/get/<id>`   | Get user by ID            |
| PUT    | `/update/<id>`| Update user info          |
| DELETE | `/delete/<id>`| Delete user by ID         |

---

##  Note
My GCP account is currently closed. This project was developed and tested earlier during my training.  
The code is provided for demonstration, and can be run by anyone with an active GCP account.  

---

 **Author:** Shama K M  
 [shamamallik@gmail.com](mailto:shamamallik@gmail.com)  
 [LinkedIn](http://www.linkedin.com/in/shama-k-m-080135306)  
