#!/usr/bin/env bash
set -uo pipefail
source "$(dirname "$0")/../test-helpers.sh"
[[ -z "${SYNAPSE_API_KEY:-}" ]] && echo "Set SYNAPSE_API_KEY" && exit 1
BASE_URL="http://localhost:4007"

U="django_user_${TEST_RUN_ID}"
B="django_batch_${TEST_RUN_ID}"
T="django-tpl-${TEST_RUN_ID}"

echo "Installing..."
pip install -q -r requirements.txt > /dev/null 2>&1

echo "Starting Django on port 4007..."
SYNAPSE_API_KEY="$SYNAPSE_API_KEY" SYNAPSE_WORKSPACE_ID="$SYNAPSE_WORKSPACE_ID" SYNAPSE_API_URL="${SYNAPSE_API_URL:-}" python manage.py runserver 4007 > /dev/null 2>&1 &
SERVER_PID=$!
trap "kill $SERVER_PID 2>/dev/null; wait $SERVER_PID 2>/dev/null" EXIT

wait_for_server "$BASE_URL" 10 || exit 1
echo "Server ready. Running tests..."

echo "── Core ──"
test_endpoint POST /api/track "{\"user_id\":\"${U}\",\"event\":\"test_event\",\"attributes\":{\"src\":\"test\"}}"
test_endpoint POST /api/track/batch "{\"events\":[{\"external_id\":\"${B}\",\"event_name\":\"e1\",\"attributes\":{}}]}"
test_endpoint POST /api/identify "{\"user_id\":\"${U}\",\"email\":\"${U}@test.com\",\"properties\":{\"plan\":\"test\"}}"
test_endpoint POST /api/identify/batch "{\"contacts\":[{\"external_id\":\"${B}\",\"email\":\"${B}@test.com\"}]}"
test_endpoint POST /api/send "{\"template_slug\":\"nonexistent-${TEST_RUN_ID}\",\"user_id\":\"${U}\",\"email\":\"${U}@test.com\",\"attributes\":{}}" "404"

echo "── Contacts ──"
test_endpoint GET /api/contacts
test_endpoint POST /api/contacts/${U}/update '{"properties":{"updated":true}}'
test_endpoint POST /api/contacts/${B}/delete '{}'

echo "── Templates ──"
test_endpoint POST /api/templates/create "{\"slug\":\"${T}\",\"name\":\"Test\",\"subject\":\"Test\",\"body_html\":\"<p>Hi</p>\",\"sender_name\":\"Test\",\"from_email\":\"test@example.com\"}"
test_endpoint GET /api/templates
test_endpoint GET /api/templates/${T}
test_endpoint POST /api/templates/${T}/update '{"subject":"Updated"}'
test_endpoint POST /api/templates/${T}/preview '{"contact":{"email":"jane@example.com","first_name":"Jane"}}'
test_endpoint POST /api/templates/${T}/delete '{}'

print_results
