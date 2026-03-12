# Search Bar API (Django)

## Project Overview
This project provides a lightweight Django API for search suggestions backed by mock data.

The API accepts a user query and returns:
- All mock items that contain the query as a substring (case-insensitive), or
- The original query itself when no matches are found.

This behavior is useful for frontend search bars where users can either pick a suggestion or continue with a brand-new search term.

## Tech Stack
- Python 3.12+
- Django 6
- django-cors-headers (for frontend requests from other origins)

## Setup
1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000`.

## Usage
### Endpoint
- `GET /api/search/?q=<your text>`
- `POST /api/search/` with JSON body: `{"query": "<your text>"}`

### Response format
```json
{
  "query": "a",
  "results": ["weekly meal planner", "this is a test"]
}
```

### Examples
1. Query with exact phrase:
   - Request: `GET /api/search/?q=This is a test`
   - Response results include: `"this is a test"`

2. Query with substring:
   - Request: `GET /api/search/?q=a`
   - Response results include all options containing `a`

3. Query with no matches:
   - Request: `GET /api/search/?q=This is a brand new search request`
   - Response: `{"query": "This is a brand new search request", "results": ["This is a brand new search request"]}`

## CORS Notes
CORS is enabled for all origins in development (`CORS_ALLOW_ALL_ORIGINS = True`) so your frontend app can call this API from another local port.

For production, replace this with a restricted allowlist of trusted origins.
