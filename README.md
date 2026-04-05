💰 Finance Data Processing Backend

🚀 Features
	•	Role-based access control (Viewer, Analyst, Admin)
	•	Financial records CRUD operations
	•	Dashboard summary (total income, expenses, net balance)
	•	Input validation and error handling
	•	Clean modular FastAPI architecture
	•	SQLite-based data persistence

⸻

🛠 Tech Stack
	•	FastAPI
	•	SQLite
	•	SQLAlchemy
	•	Pydantic
	•	Passlib (for password hashing)

⸻

📊 APIs
	•	/users → Create & manage users
	•	/records → Manage financial records
	•	/dashboard/summary → Financial analytics

Run 
	•	pip install -r requirements.txt
    .   python3 -m uvicorn app.main:app --reload

API Documentation

Interactive API documentation is automatically generated using FastAPI (Swagger UI).

🔗 Access Docs

Open the following URL in your browser after running the server:
http://127.0.0.1:8000/docs

/Users/mac/Developer/Zorvyn-finance-backend/Screenshot 2026-04-05 at 1.29.31 PM.png
/Users/mac/Developer/Zorvyn-finance-backend/Screenshot 2026-04-05 at 1.29.41 PM.png