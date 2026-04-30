import json
import os
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_GET, require_http_methods
from pyrx_synapse import Synapse

def get_synapse():
    return Synapse(api_key=settings.SYNAPSE_API_KEY, workspace_id=settings.SYNAPSE_WORKSPACE_ID, base_url=os.environ.get("SYNAPSE_API_URL", "https://synapse-api.pyrx.tech"))

def safe(fn):
    def wrapper(request, *args, **kwargs):
        try:
            return fn(request, *args, **kwargs)
        except Exception as e:
            status = getattr(e, 'status_code', 500) or getattr(e, 'status', 500) or 500
            return JsonResponse({"error": str(e)}, status=status)
    wrapper.__name__ = fn.__name__
    return wrapper

# Core
@csrf_exempt
@require_POST
@safe
def track_event(request):
    b = json.loads(request.body)
    with get_synapse() as c:
        return JsonResponse(c.track(external_id=b["user_id"], event_name=b["event"], attributes=b.get("attributes", {})))

@csrf_exempt
@require_POST
@safe
def track_batch(request):
    with get_synapse() as c:
        return JsonResponse(c.track_batch(events=json.loads(request.body)["events"]))

@csrf_exempt
@require_POST
@safe
def identify_contact(request):
    b = json.loads(request.body)
    with get_synapse() as c:
        return JsonResponse(c.identify(external_id=b["user_id"], email=b["email"], properties=b.get("properties", {})))

@csrf_exempt
@require_POST
@safe
def identify_batch(request):
    with get_synapse() as c:
        return JsonResponse(c.identify_batch(contacts=json.loads(request.body)["contacts"]))

@csrf_exempt
@require_POST
@safe
def send_email(request):
    b = json.loads(request.body)
    with get_synapse() as c:
        return JsonResponse(c.send(template_slug=b["template_slug"], to={"user_id": b["user_id"], "email": b["email"]}, attributes=b.get("attributes", {})))

# Contacts
@safe
def list_contacts(request):
    with get_synapse() as c:
        r = c.contacts.list(page=int(request.GET.get("page", 1)), limit=int(request.GET.get("limit", 20)))
    return JsonResponse(r, safe=False)

@safe
def get_contact(request, contact_id):
    with get_synapse() as c:
        return JsonResponse(c.contacts.get(contact_id))

@csrf_exempt
@safe
def update_contact(request, external_id):
    with get_synapse() as c:
        return JsonResponse(c.contacts.update(external_id, data=json.loads(request.body)))

@csrf_exempt
@safe
def delete_contact(request, external_id):
    with get_synapse() as c:
        c.contacts.delete(external_id)
    return JsonResponse({"success": True})

# Templates
@safe
def list_templates(request):
    with get_synapse() as c:
        return JsonResponse(c.templates.list(), safe=False)

@csrf_exempt
@require_POST
@safe
def create_template(request):
    with get_synapse() as c:
        return JsonResponse(c.templates.create(json.loads(request.body)))

@safe
def get_template(request, slug):
    with get_synapse() as c:
        return JsonResponse(c.templates.get(slug))

@csrf_exempt
@safe
def update_template(request, slug):
    with get_synapse() as c:
        return JsonResponse(c.templates.update(slug, params=json.loads(request.body)))

@csrf_exempt
@safe
def delete_template(request, slug):
    with get_synapse() as c:
        c.templates.delete(slug)
    return JsonResponse({"success": True})

@csrf_exempt
@require_POST
@safe
def preview_template(request, slug):
    with get_synapse() as c:
        return JsonResponse(c.templates.preview(slug, params=json.loads(request.body)))
