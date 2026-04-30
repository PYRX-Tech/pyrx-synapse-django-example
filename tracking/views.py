import json
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_GET, require_http_methods
from pyrx_synapse import Synapse

def get_synapse() -> Synapse:
    return Synapse(api_key=settings.SYNAPSE_API_KEY, workspace_id=settings.SYNAPSE_WORKSPACE_ID)

# ── Core ──
@csrf_exempt
@require_POST
def track_event(request):
    b = json.loads(request.body)
    with get_synapse() as c:
        r = c.track(external_id=b["user_id"], event_name=b["event"], attributes=b.get("attributes", {}))
    return JsonResponse(r)

@csrf_exempt
@require_POST
def track_batch(request):
    with get_synapse() as c:
        r = c.track_batch(events=json.loads(request.body)["events"])
    return JsonResponse(r)

@csrf_exempt
@require_POST
def identify_contact(request):
    b = json.loads(request.body)
    with get_synapse() as c:
        r = c.identify(external_id=b["user_id"], email=b["email"], properties=b.get("properties", {}))
    return JsonResponse(r)

@csrf_exempt
@require_POST
def identify_batch(request):
    with get_synapse() as c:
        r = c.identify_batch(contacts=json.loads(request.body)["contacts"])
    return JsonResponse(r)

@csrf_exempt
@require_POST
def send_email(request):
    b = json.loads(request.body)
    with get_synapse() as c:
        r = c.send(template_slug=b["template_slug"], to={"user_id": b["user_id"], "email": b["email"]}, attributes=b.get("attributes", {}))
    return JsonResponse(r)

# ── Contacts ──
@require_GET
def list_contacts(request):
    with get_synapse() as c:
        r = c.contacts.list(page=int(request.GET.get("page", 1)), limit=int(request.GET.get("limit", 20)))
    return JsonResponse(r, safe=False)

@require_GET
def get_contact(request, contact_id):
    with get_synapse() as c:
        r = c.contacts.get(contact_id)
    return JsonResponse(r)

@csrf_exempt
@require_http_methods(["PUT"])
def update_contact(request, external_id):
    with get_synapse() as c:
        r = c.contacts.update(external_id, data=json.loads(request.body))
    return JsonResponse(r)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_contact(request, external_id):
    with get_synapse() as c:
        c.contacts.delete(external_id)
    return JsonResponse({"success": True})

# ── Templates ──
@require_GET
def list_templates(request):
    with get_synapse() as c:
        r = c.templates.list()
    return JsonResponse(r, safe=False)

@csrf_exempt
@require_POST
def create_template(request):
    with get_synapse() as c:
        r = c.templates.create(json.loads(request.body))
    return JsonResponse(r)

@require_GET
def get_template(request, slug):
    with get_synapse() as c:
        r = c.templates.get(slug)
    return JsonResponse(r)

@csrf_exempt
@require_http_methods(["PUT"])
def update_template(request, slug):
    with get_synapse() as c:
        r = c.templates.update(slug, params=json.loads(request.body))
    return JsonResponse(r)

@csrf_exempt
@require_http_methods(["DELETE"])
def delete_template(request, slug):
    with get_synapse() as c:
        c.templates.delete(slug)
    return JsonResponse({"success": True})

@csrf_exempt
@require_POST
def preview_template(request, slug):
    with get_synapse() as c:
        r = c.templates.preview(slug, params={"attributes": json.loads(request.body).get("attributes", {})})
    return JsonResponse(r)
