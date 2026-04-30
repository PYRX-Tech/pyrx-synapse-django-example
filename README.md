# Synapse Django Example

All 16 SDK endpoints with [pyrx-synapse](https://pypi.org/project/pyrx-synapse/) + Django.

## Setup

1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env`
4. `python manage.py runserver`

## Endpoints

**Core:** POST /api/track, /api/track/batch, /api/identify, /api/identify/batch, /api/send
**Contacts:** GET /api/contacts, GET /api/contacts/<id>, PUT /api/contacts/<id>/update, DELETE /api/contacts/<id>/delete
**Templates:** GET /api/templates, POST /api/templates/create, GET/PUT/DELETE /api/templates/<slug>, POST /api/templates/<slug>/preview

- [Synapse Docs](https://synapse.pyrx.tech/developers)
