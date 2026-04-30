import json
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from pyrx_synapse import Synapse

def get_synapse() -> Synapse:
    return Synapse(
        api_key=settings.SYNAPSE_API_KEY,
        workspace_id=settings.SYNAPSE_WORKSPACE_ID,
    )

@csrf_exempt
@require_POST
def track_event(request):
    body = json.loads(request.body)
    with get_synapse() as client:
        client.track(
            external_id=body["user_id"],
            event_name=body["event"],
            attributes=body.get("attributes", {}),
        )
    return JsonResponse({"success": True})

@csrf_exempt
@require_POST
def identify_contact(request):
    body = json.loads(request.body)
    with get_synapse() as client:
        client.identify(
            external_id=body["user_id"],
            email=body["email"],
            properties=body.get("properties", {}),
        )
    return JsonResponse({"success": True})
