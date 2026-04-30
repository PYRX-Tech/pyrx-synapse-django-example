#!/usr/bin/env bash
set -uo pipefail
source "$(dirname "$0")/../test-helpers.sh"
[[ -z "${SYNAPSE_API_KEY:-}" ]] && echo "Set SYNAPSE_API_KEY" && exit 1
BASE_URL="http://localhost:4007"

echo "Installing..."
pip install -q -r requirements.txt > /dev/null 2>&1

echo "Starting Django on port 4007..."
python manage.py runserver 4007 > /dev/null 2>&1 &
SERVER_PID=$!
trap "kill $SERVER_PID 2>/dev/null; wait $SERVER_PID 2>/dev/null" EXIT

wait_for_server "$BASE_URL" 10 || exit 1
echo "Server ready. Running tests..."

echo "── Core ──"
test_endpoint POST /api/track '{"user_id":"test_u","event":"test_event","attributes":{"src":"test"}}'
test_endpoint POST /api/track/batch '{"events":[{"external_id":"u1","event_name":"e1","attributes":{}}]}'
test_endpoint POST /api/identify '{"user_id":"test_u","email":"test@example.com","properties":{"plan":"test"}}'
test_endpoint POST /api/identify/batch '{"contacts":[{"external_id":"u1","email":"u1@test.com"}]}'
test_endpoint POST /api/send '{"template_slug":"welcome","user_id":"test_u","email":"test@example.com","attributes":{}}' "404"

echo "── Contacts ──"
test_endpoint GET /api/contacts
test_endpoint POST /api/contacts/test_u/update '{"properties":{"updated":true}}'
test_endpoint POST /api/contacts/test_u/delete '{}'

echo "── Templates ──"
test_endpoint POST /api/templates/create '{"slug":"test-tpl","name":"Test","subject":"Test","body_html":"<p>Hi</p>","sender_name":"Test","from_email":"test@example.com"}'
test_endpoint GET /api/templates
test_endpoint GET /api/templates/test-tpl
test_endpoint POST /api/templates/test-tpl/update '{"subject":"Updated"}'
test_endpoint POST /api/templates/test-tpl/preview '{"contact":{"email":"jane@example.com","first_name":"Jane"}}'
test_endpoint POST /api/templates/test-tpl/delete '{}'

print_results
