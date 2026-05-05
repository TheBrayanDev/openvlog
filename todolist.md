# VLOG Project - Todo List

## Backend (FastAPI) - Done ✓
- [x] Setup venv and install dependencies
- [x] Create `app/models/schemas.py` with VehicleRecordCreate, VehicleRecordResponse
- [x] Create `app/models/vehicle.py` with SQLAlchemy VehicleRecord model
- [x] Create `app/models/database.py` with SQLite/PostgreSQL support
- [x] Create `app/configs/config.py` with environment settings
- [x] Create `app/services/status_service.py` for status calculation and payment projection
- [x] Create `app/services/service.py` with CRUD operations
- [x] Create `app/routers/vehicle_router.py` with API endpoints
- [x] Update `app/main.py` with FastAPI app, CORS, and startup events
- [x] Create `.env` file for environment variables
- [x] Update `requirements.txt` with all dependencies

## Frontend (HTML + Tailwind CSS) - Done ✓
- [x] Create `vlog-web/index.html` with responsive dashboard
- [x] Create `vlog-web/app.js` with API integration
- [x] Quick-Action buttons: Tax, Transit Rights, SOAT, RTM, Maintenance
- [x] Forms with manual discount fields and limit dates
- [x] Maintenance form with description textarea
- [x] Records list with status badges and filtering

## Docker - Done ✓
- [x] Create `docker-compose.yml` with PostgreSQL and FastAPI services
- [x] PostgreSQL service with healthcheck
- [x] Backend service with environment variables

## Remaining Tasks

### Backend
- [ ] Test all API endpoints via `/docs`
- [ ] Add input validation for maintenance_details (min length)
- [ ] Add pagination to GET `/api/records/`
- [ ] Add PUT endpoint for updating records
- [ ] Add database migration support (Alembic)
- [ ] Add logging configuration
- [ ] Add unit tests in `app/tests/`

### Frontend
- [ ] Install Node.js and migrate to React + Vite + Tailwind CSS (proper SPA)
- [ ] Add form validation feedback
- [ ] Add loading states and error handling UI
- [ ] Add edit functionality for existing records
- [ ] Add confirmation modals for delete/mark paid actions
- [ ] Add date formatting for Spanish locale (es-CO)
- [ ] Add status color legend/explanation
- [ ] Add print-friendly view for records

### Documentation
- [ ] Update `README.md` with project-specific information
- [ ] Add API endpoint examples with curl
- [ ] Add screenshots of the dashboard
- [ ] Document the manual discount logic
- [ ] Add deployment instructions for production

### DevOps
- [ ] Add `.gitignore` (exclude `.venv/`, `vlog.db`, `__pycache__/`)
- [ ] Add GitHub Actions for CI/CD
- [ ] Add `Makefile` for common commands
- [ ] Configure production settings (gunicorn, nginx)
- [ ] Add database backup scripts

### Security
- [ ] Enable API Key authentication (set `API_KEYS` env var)
- [ ] Add rate limiting
- [ ] Add input sanitization for text fields
- [ ] HTTPS/TLS configuration for production

## Quick Start
```bash
# Backend only (SQLite)
source .venv/bin/activate
python -m uvicorn app.main:app --reload --port 8000

# Frontend (static server)
cd vlog-web && python -m http.server 3000

# Full stack with Docker
docker-compose up --build
```

## Testing the API
```bash
# Health check
curl http://localhost:8000/health

# Create a Tax record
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

# List records
curl http://localhost:8000/api/records/
```
