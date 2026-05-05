# VLOG (Vehicle Log System) - Manual Control Edition

## Overview
VLOG is a vehicle record management system designed for users in Girón, Santander. It tracks scheduled payments (departmental taxes, transit rights, SOAT, RTM) and maintenance logs with **full manual control** over deadlines and discounts.

**Core Rule:** No automatic discounts. All percentages and validity dates are user-defined during record creation.

**Context:** Girón, Santander | Reference Date: May 4, 2026

---

## Tech Stack
### Backend
- FastAPI (Python 3.12) with SQLAlchemy ORM
- PostgreSQL 16 (production) / SQLite (local development)
- Pydantic v2 for request/response validation
- Uvicorn ASGI server

### Frontend
- React 18 + Vite build tool
- Tailwind CSS for responsive styling
- Axios for API communication
- Nginx for static file serving (production)

### Deployment
- Docker Compose for full stack orchestration
- 3 containers: PostgreSQL, FastAPI backend, Nginx+React frontend

---

## Project Structure
```
openvlog/
├── app/                          # Backend (FastAPI)
│   ├── configs/                  # Environment configuration
│   │   └── config.py            # Settings from env vars
│   ├── models/                   # Data layer
│   │   ├── database.py           # SQLAlchemy engine/session
│   │   ├── schemas.py            # Pydantic request/response models
│   │   └── vehicle.py            # VehicleRecord ORM model
│   ├── routers/                  # API routes
│   │   └── vehicle_router.py    # /api/records endpoints
│   ├── services/                 # Business logic
│   │   ├── service.py           # CRUD operations
│   │   └── status_service.py    # Status/discount calculation
│   ├── security/                 # API keys, encryption utilities
│   └── main.py                  # FastAPI app entry point
├── vlog-web/                     # Frontend (React)
│   ├── src/                      # Application code
│   │   ├── App.jsx               # Main dashboard component
│   │   └── services/api.js       # Axios API client
│   ├── public/                   # Static assets
│   ├── Dockerfile                # Frontend Dockerfile (Node+Nginx)
│   ├── vite.config.js            # Vite config with API proxy
│   └── package.json              # Node.js dependencies
├── docker-compose.yml            # Full stack orchestration
├── Dockerfile                    # Backend Dockerfile (Python)
├── requirements.txt               # Python dependencies
├── .env                          # Local environment variables
└── README.md                     # This file
```

---

## Quick Start

### Option 1: Docker Compose (Recommended)
Start the full stack (database + backend + frontend):
```bash
docker compose up --build -d
```

**Access:**
- Frontend Dashboard: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation (Swagger UI): http://localhost:8000/docs

**Stop:**
```bash
docker compose down -v  # -v removes database volume
```

### Option 2: Local Development
#### Backend (FastAPI)
```bash
# Setup venv
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start with auto-reload (uses SQLite by default)
python -m uvicorn app.main:app --reload --port 8000
```

#### Frontend (React)
```bash
cd vlog-web

# Install Node.js (if needed)
curl -fsSL https://fnm.vercel.app/install | bash
fnm install 20 && fnm use 20

# Install dependencies
npm install

# Start dev server (proxies /api to backend)
npm run dev
```

---

## API Endpoints
Base URL: `http://localhost:8000/api/records`

| Method | Endpoint | Description |
|--------|-----------|-------------|
| GET    | `/`       | List all records (filter: `?plate=ABC123`) |
| POST   | `/`       | Create new vehicle record |
| GET    | `/{id}`   | Get single record by ID |
| PATCH  | `/{id}/pay` | Mark record as paid |
| DELETE | `/{id}`   | Delete record |

### Example: Create Tax Record
```bash
curl -X POST http://localhost:8000/api/records/ \
  -H "Content-Type: application/json" \
  -d '{
    "plate": "ABC123",
    "record_type": "Tax",
    "amount": 250000,
    "limit_date": "2026-06-30",
    "discount_percent": 10,
    "discount_limit_date": "2026-05-31"
  }'
```

---

## Frontend Features
### Dashboard
- **Quick-Action Sidebar** with 5 scheduling buttons:
  1. Departamental Tax (Santander) - default limit date June 30, 2026
  2. Transit Rights (Girón Municipality)
  3. SOAT (Mandatory Insurance)
  4. RTM (Tecno-mecánica Inspection)
  5. Maintenance (Detailed work logs)

### Forms
- **Legal Payments:** Amount, Limit Date (Fecha Límite), optional manual discount % and validity date
- **Maintenance:** Textarea for precise work descriptions (e.g., "Change M50B25 head gasket"), total cost, performed date

### Records List
- Color-coded status badges: Paid (green), Pending (blue), Due Soon (yellow), Overdue (red)
- Filter by vehicle plate
- Actions: Mark as Paid, Delete

---

## Key Logic
### Manual Discount Calculation
Discount is applied only when ALL conditions are met:
1. `discount_percent` > 0 (user-defined)
2. Current date (May 4, 2026) ≤ `discount_limit_date`
3. Record is not yet marked as paid

Final Price = Amount × (1 - discount_percent/100)

### Status Calculation
| Status | Condition |
|--------|-----------|
| Paid | `is_paid = true` |
| Overdue | `limit_date` < May 4, 2026 |
| Due Soon | `limit_date` is within 30 days of May 4, 2026 |
| Pending | `limit_date` is more than 30 days away |

---

## Environment Variables
### Local Development (`.env`)
```env
# Database (SQLite for local, PostgreSQL for Docker)
DATABASE_URL=sqlite:///./vlog.db

# Security (empty = open access for development)
API_KEYS=
```

### Docker Compose
Variables are configured in `docker-compose.yml`:
- Backend connects to PostgreSQL container via `postgresql://vlog:vlog@db:5432/vlogdb`
- Frontend proxies `/api` requests to backend container

---

## License
MIT
