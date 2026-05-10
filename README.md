# StarOfDavid - Investment Property Analysis Application

StarOfDavid is an automated platform designed to identify, analyze, and report on real estate investment opportunities. It specifically targets properties listed on MLS and NTRIES databases that have been on the market for 30 days or more.

## Key Features

- **Automated Data Extraction:** Scrapes MLS and NTRIES platforms for property listings.
- **Advanced Analysis:** Evaluates property costs, market comparables, and historical data to identify investment potential.
- **Daily Reporting:** Generates comprehensive daily reports with strategic investment recommendations.
- **Modern UI:** Interactive dashboard for visualizing property data and analysis results.
- **Cloud-Ready:** Designed for deployment on Google Cloud Platform with scalable storage and compute.

## Project Structure

- `backend/`: Python FastAPI application handling data extraction, analysis, and API services.
- `frontend/`: React with TypeScript frontend for the user dashboard.
- `docs/`: Project documentation, including design and implementation plans.
- `gcp/`: Placeholder for Google Cloud Platform infrastructure configurations.

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js & npm
- Google Cloud Project (for cloud features)

### Local Development

#### Backend

1.  Navigate to `backend/`.
2.  Install dependencies: `pip install -r requirements.txt`.
3.  Set up your environment variables in a `.env` file (see `.env.example`).
4.  Run the server: `uvicorn src.main:app --reload`.

#### Frontend

1.  Navigate to `frontend/`.
2.  Install dependencies: `npm install`.
3.  Run the development server: `npm run dev`.

## Documentation

- [Design Document](docs/design.md)
- [Implementation Plan](docs/implementation_plan.md)
- [Contributing Guidelines](CONTRIBUTING.md)

## License

This project is licensed under the [MIT License](LICENSE).
