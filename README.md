# 💰 FinPilotV2

**FinPilotV2** is a full-stack personal finance management platform that helps users track expenses, manage multiple financial accounts, gain AI-powered spending insights, and forecast future expenses using time-series analytics.

Built with a modern tech stack, FinPilot combines **Next.js**, **Node.js**, **Python FastAPI**, **Prophet**, **MySQL**, and **AWS** to deliver a scalable and intelligent finance management experience.

---

## ✨ Features

* 📊 **Expense & Income Tracking**

  * Record and categorize financial transactions.
  * View detailed transaction history.

* 🏦 **Multiple Account Support**

  * Manage multiple bank accounts, wallets, or cash accounts under a single user profile.

* 🤖 **AI Expense Prediction**

  * Forecast next month's expenses using Facebook Prophet time-series forecasting.
  * Analyze historical spending patterns to generate predictions.

* 📈 **Financial Analytics**

  * Monthly spending trends.
  * Expense breakdowns.
  * Interactive charts and visualizations.

* 📄 **OCR Receipt Scanning**

  * Scan receipts and automatically extract transaction details using OCR.

* 🔐 **Authentication & User Management**

  * Secure authentication and user-specific financial data.

* ☁️ **Cloud Deployment**

  * Hosted on AWS EC2.
  * Configured for high availability and reliable access.

---

## 🛠️ Tech Stack

### Frontend

* Next.js
* React
* Tailwind CSS
* Axios

### Backend

* Node.js
* Express.js
* FastAPI (Python)
* Prophet (Time-Series Forecasting)

### Database

* MySQL

### AI & Analytics

* Facebook Prophet
* Pandas
* Matplotlib

### Cloud & Deployment

* AWS EC2
* High Availability Deployment

---

## 🏗️ System Architecture

```text
                    +----------------+
                    |    Next.js UI  |
                    +-------+--------+
                            |
                            |
                    Node.js / Express
                            |
             +--------------+--------------+
             |                             |
             |                             |
         MySQL Database             FastAPI Service
                                           |
                                    Prophet + Pandas
                                           |
                                   Expense Forecasting
```

---

## 🚀 Key Highlights

* Intelligent expense forecasting using Prophet.
* OCR-powered receipt scanning.
* Multi-account financial management.
* Interactive financial dashboards.
* RESTful APIs.
* Scalable cloud deployment on AWS EC2.
* Modular architecture separating business logic and ML services.

---

## 📂 Project Structure

```text
FinPilot/
│
├── frontend/           # Next.js application
├── backend/            # Node.js + Express APIs
├── fastapi-backend/    # Prophet forecasting service
├── database/           # SQL scripts
├── public/
└── README.md
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/FinPilotV2.git
cd FinPilot
```

### Install frontend

```bash
cd frontend
npm install
npm run dev
```

### Install backend

```bash
cd backend
npm install
npm start
```

### Install FastAPI service

```bash
cd fastapi-backend

pip install -r requirements.txt

uvicorn main:app --reload
```

---

## 🔮 Expense Prediction Workflow

1. User transaction history is collected.
2. Historical monthly expenses are aggregated.
3. Data is passed to the FastAPI prediction service.
4. Prophet trains on historical spending patterns.
5. The model forecasts the next month's expected expense.
6. Prediction is displayed in the analytics dashboard.



## 👨‍💻 Author

**Aman Mourya**

If you found this project useful, consider giving it a ⭐ on GitHub!
