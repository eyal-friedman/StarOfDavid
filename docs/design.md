# StarOfDavid Investment Property Analysis Application Design

**Date:** May 10, 2026
**Version:** 0.1 (Initial Draft)

## 1. Introduction & Goals
The application will automate the identification, analysis, and reporting of properties listed on the MLS and NTRIES platforms for over 30 days, aiming to provide actionable investment opportunities and strategic recommendations.

## 2. Architecture & Data Flow
### Core Modules
*   **Web Interaction Module:** Utilizes browser automation (Playwright/Selenium) to log into MLS/NTRIES (with user-prompted credentials for testing) and extract key data: listing price, days on market, property type, square footage, and property history.
*   **Data Processing Module:** Cleans, validates, structures extracted data, and filters for properties listed >30 days.
*   **Analysis Engine Module:** Identifies investment opportunities based on defined criteria and suggests initial strategies.
*   **Reporting Module:** Compiles findings into a daily report.

### Data Flow
Credentials (prompted) -> Web Interaction -> Data Extraction -> Data Processing -> Analysis Engine -> Reporting -> Output.

## 3. UI & Cloud Strategy
*   **Cloud Provider:** Google Cloud Platform (GCP).
*   **User Interface:** A modern web application built with React/TypeScript for the frontend and Python/FastAPI for the backend API. Features will include a dashboard, input forms, data visualizations, and detailed report views.
*   **GCP Services:**
    *   Hosting: Google Cloud Run / App Engine.
    *   Database: Google Cloud SQL for PostgreSQL.
    *   Storage: Google Cloud Storage for reports.
*   **Credential Management:** User-prompted for test runs; future automation will use GCP Secret Manager.

## 4. Analysis Engine Logic
*   **Cost/Budget:** Primarily based on listing price relative to market comparables. Focuses on properties priced favorably for appreciation or rental yield.
*   **Opportunity Criteria:** Properties >30 days on market, significant price reductions, below market CMA score, focus on Single-Family Homes/Multi-Unit Dwellings, and historical indicators of distress.
*   **Initial Strategy:** "Value-Add Opportunity" (Fix/Flip or Buy/Hold for Rental Income).

## 5. Daily Report Structure
*   **Format:** Accessible via UI dashboard and downloadable as CSV.
*   **Sections:**
    1.  **Executive Summary:** Count of properties, market snapshot, investment opportunities highlight.
    2.  **Properties List (>30 Days):** Table with ID, Address, Type, Price, DOM, SqFt, History Snippet.
    3.  **Detailed Analysis:** For flagged opportunities (Property Summary, Cost/Budget Insights, Market Context, Investment Potential Score).
    4.  **Investment Strategy Recommendations:** Proposed strategy per opportunity.
