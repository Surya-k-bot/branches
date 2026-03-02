# Annadhan Connect – Food Waste Management & Redistribution Platform

Production-ready full-stack blueprint to connect food donors (hotels, marriage halls, event organizers) with NGOs/trusts/old-age homes in India.

## Tech Stack
- **Frontend:** React (hooks + functional components), React Router, Context API, Axios, Tailwind CSS
- **Backend:** Django, Django REST Framework, SimpleJWT
- **Database:** Supabase PostgreSQL
- **Auth:** JWT (access/refresh)

## Monorepo Structure

```text
backend/
  annadhan_connect/
  apps/
    users/
    donations/
    requests_api/
frontend/
  src/
    api/
    components/
    context/
    pages/
```

## Database Schema (Supabase PostgreSQL)

### users_user
- id (PK)
- name
- email (unique)
- phone
- role (DONOR | NGO | ADMIN)
- address
- latitude
- longitude
- created_at

### donations_fooddonation
- id (PK)
- donor_id (FK -> users_user)
- food_type (VEG | NON_VEG)
- quantity
- cooked_time
- expiry_time
- description
- image_url
- status (AVAILABLE | ACCEPTED | PICKED | COMPLETED)
- created_at

### requests_api_donationrequest
- id (PK)
- food_id (FK -> donations_fooddonation)
- ngo_id (FK -> users_user)
- status (PENDING | ACCEPTED | REJECTED | COMPLETED)
- pickup_time
- created_at

## API Endpoints

### Auth APIs
- `POST /api/register/`
- `POST /api/login/`
- `GET /api/profile/`

### Donation APIs
- `POST /api/donations/create/`
- `GET /api/donations/`
- `GET /api/donations/<id>/`
- `PATCH /api/donations/update-status/`

### Request APIs
- `POST /api/request/`
- `GET /api/request/my-requests/`
- `PATCH /api/request/update/`

## Backend Highlights
- Custom user model with role-based access.
- JWT authentication with custom claims (`role`, `name`).
- Role-based permissions for Donor/NGO/Admin flows.
- Food expiry validation and status workflow handling.
- Location-based NGO matching using haversine distance filter.

## Frontend Highlights
- Context-driven auth state + protected routes.
- Role-based dashboard routing:
  - Donor: create donation, track history.
  - NGO: nearby donations, accept and track requests.
  - Admin: user/donation analytics.
- Axios interceptor injects Bearer token automatically.

## JWT Flow
1. Register via `/api/register/`
2. Login at `/api/login/` and store `access` + `refresh`
3. Send `Authorization: Bearer <access>` on protected requests
4. Use refresh-token endpoint from SimpleJWT if implementing silent refresh.

## Setup Instructions

### 1) Supabase Setup
1. Create a Supabase project.
2. Copy database host, port, username, password, db name.
3. Add values to `backend/.env` from `backend/.env.example`.
4. Ensure SSL mode is `require`.

### 2) Backend Setup
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### 3) Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

## Deployment Guide

### Backend Deployment (Render/Railway/EC2)
1. Set environment variables from `.env.example`.
2. Build command: `pip install -r requirements.txt && python manage.py migrate`
3. Start command: `gunicorn annadhan_connect.wsgi:application --bind 0.0.0.0:$PORT`
4. Add allowed hosts and CORS frontend domain.

### Frontend Deployment (Vercel/Netlify)
1. Set `VITE_API_BASE_URL` to backend API URL.
2. Build command: `npm run build`
3. Publish directory: `dist`

## Production Hardening Checklist
- Enable HTTPS everywhere.
- Use strong `DJANGO_SECRET_KEY`.
- Restrict CORS origins.
- Add rate-limiting and API throttling.
- Configure logging/monitoring (Sentry + structured logs).
- Add background workers for notifications (Celery + Redis).
- Optional upgrades: Google Maps APIs, SMS/email alerts, volunteer module, ratings.

## API Integration Example (Axios)

```js
import apiClient from './api/client';

export const createDonation = async (payload) => {
  const { data } = await apiClient.post('/donations/create/', payload);
  return data;
};
```
