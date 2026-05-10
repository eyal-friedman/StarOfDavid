# StarOfDavid User Manual

Welcome to the StarOfDavid Investment Property Analysis platform. This guide will help you understand how to use the dashboard to identify high-potential real estate investments.

## 1. Accessing the Dashboard
By default, the local development dashboard is hosted at: `http://localhost:5173` (or port `5174` if `5173` is busy).

## 2. Generating a Report
The application generates reports on-demand based on your MLS/NTREIS credentials.

1.  **Locate the Credentials Form:** At the top of the dashboard, you will see fields for "Username" and "Password".
2.  **Enter Credentials:** Provide your official NTREIS or MLS login details.
3.  **Fetch Report:** Click the **"Fetch Daily Report"** button.
4.  **Wait for Processing:** The system will initialize a secure browser session to scrape data, process it through the analysis engine, and generate results. This typically takes **10-20 seconds**.

## 3. Understanding the Dashboard

### Summary Cards
- **Total Analyzed:** The number of properties retrieved from the platforms that met the initial 30-day criteria.
- **Opportunities:** The subset of properties flagged by the engine as having an Investment Score of 7 or higher.
- **Avg Listing Price:** The average price of all properties currently under analysis.

### Investment Opportunities Table
This table highlights the properties you should investigate first:
- **Address:** The physical location of the property.
- **Price:** Current listing price.
- **DOM:** Days on Market (the longer it's been listed, the more motivated the seller might be).
- **Score:** A calculated rating from 1 to 10.
    - **8-10 (Green):** High potential opportunity.
    - **7 (Orange):** Moderate potential.
- **Strategy:** The recommended path forward (e.g., "Fix and Flip" for properties with large price drops, "Rental Income" for stable market-value properties).

## 4. Troubleshooting
- **"Failed to fetch daily report":** Ensure the backend server is running (`uvicorn src.main:app`).
- **Loading indefinitely:** Check the backend terminal logs to see if the web scraper encountered a timeout or a CAPTCHA on the target site.
- **Empty results:** This may happen if no properties on the platform currently meet the 30-day listing criteria.

## 5. Security Note
Your credentials are used only for the duration of the scraping session. In this prototype, they are passed to the backend via query parameters for ease of use during testing.
