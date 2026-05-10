# StarOfDavid Investment Property Analysis Design

**Version:** 1.0 (Post-Prototype)
**Date:** May 10, 2026

## 1. Architectural Overview
The StarOfDavid platform is built as a decoupled web application, enabling independent scaling of the scraping services and the user interface.

- **Frontend:** Single Page Application (SPA) built with React and TypeScript.
- **Backend:** RESTful API built with FastAPI, utilizing synchronous endpoints for reliable integration with the Playwright browser automation library.
- **Database:** Relational schema managed by SQLAlchemy. Designed for PostgreSQL but supports SQLite for local development.

## 2. Core Modules & Logic

### Analysis Engine (`src/services/analysis_engine.py`)
The engine uses a weighted scoring system (Scale of 1-10) to flag properties:
- **Days on Market (DOM):** 
    - 30+ days: +2 points
    - 90+ days: +4 points
- **Price vs. Comparables:**
    - 10-20% below market: +3 points
    - 20%+ below market: +5 points
- **Price History:**
    - Detected "Price Drop" or "Reduced": +2 points
- **Opportunity Threshold:** Properties scoring **7 or higher** are flagged as opportunities.

### Reporting Module (`src/services/reporting.py`)
Aggregates analyzed property data into a structured daily summary:
- Calculates average listing prices.
- Filters and counts top opportunities.
- Formats date-stamped JSON reports for the frontend.

### Web Scraper (`src/services/web_scraper.py`)
Built with **Playwright Chromium**.
- **Login:** Handles automated authentication flows.
- **Navigation:** Traverses listing results.
- **Resilience:** Captures screenshots on failure to aid in resolving UI-based breaking changes on target platforms.

## 3. Data Flow
1. **Trigger:** User enters credentials and clicks "Fetch" on the React Dashboard.
2. **Request:** Frontend sends GET request to `/report/daily` with credentials as parameters.
3. **Scrape:** Backend initializes Playwright, logs into NTREIS/MLS, and extracts property details.
4. **Analyze:** Data is passed to the Analysis Engine to calculate scores and strategies.
5. **Summarize:** Reporting module compiles a JSON payload.
6. **Response:** Backend returns the report; Frontend updates the dashboard UI.

## 4. Cloud Implementation Strategy
- **Google Cloud Run:** For hosting the FastAPI and React services (containerized).
- **Google Cloud SQL:** Managed PostgreSQL instance for persistent property tracking.
- **GCP Secret Manager:** For production-grade management of sensitive credentials.
