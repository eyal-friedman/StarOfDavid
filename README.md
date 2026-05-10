# StarOfDavid - Investment Property Analysis Application

StarOfDavid is an automated platform designed to identify, analyze, and report on real estate investment opportunities. It targets properties listed on MLS and NTREIS databases that have been on the market for 30 days or more.

## 🚀 Key Features

- **Interactive Dashboard:** Modern React-based UI for managing and viewing reports.
- **On-Demand Scaping:** Enter your MLS/NTREIS credentials directly in the UI to trigger fresh data extraction.
- **Smart Analysis Engine:** Evaluates properties based on Days on Market (DOM), price reductions, and market comparables.
- **Investment Scoring:** Each property is assigned a score (1-10) and a recommended strategy (e.g., Fix & Flip, Rental).
- **Daily Reporting:** Aggregated summaries of market trends and the best identified opportunities.

## 🛠️ Tech Stack

- **Frontend:** React, TypeScript, Vite, Axios.
- **Backend:** Python, FastAPI, Playwright (for automation), SQLAlchemy.
- **Database:** PostgreSQL (Cloud SQL ready), SQLite (local testing).
- **Cloud:** Designed for Google Cloud Platform (Cloud Run, Cloud SQL).

## 📁 Project Structure

- `backend/`: FastAPI application containing services for scraping, analysis, and reporting.
- `frontend/`: React application providing the user dashboard.
- `docs/`: Technical documentation, design specifications, and user guides.
- `gcp/`: Configuration placeholders for Google Cloud infrastructure.

## 💻 Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+ & npm
- [Git](https://git-scm.com/)

### 1. Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m playwright install chromium
```
Create a `.env` file based on `.env.example`.

### 2. Frontend Setup
```bash
cd frontend
npm install
```

### 3. Running Locally
**Start Backend:**
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

**Start Frontend:**
```bash
cd frontend
npm run dev
```
Open [http://localhost:5173](http://localhost:5173) (or the port shown in your terminal).

## 📖 Documentation
- [Design Document](docs/design.md)
- [User Manual](docs/USER_MANUAL.md)
- [Implementation Plan](docs/implementation_plan.md)
- [Contributing](CONTRIBUTING.md)

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
