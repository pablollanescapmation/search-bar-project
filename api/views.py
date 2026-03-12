import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods


MOCK_DATA = [
    'grocery store list',
    'weekly meal planner',
    'this is a test',
    'a new item here',
    'project kickoff notes',
    'weekend travel ideas',
    'coffee shop checklist',
    'home office upgrades',
    'book club discussion topics',
    'birthday party supplies',
]

QUERY_KEYS = ('query', 'q', 'text', 'search', 'term')


def _first_value_from_mapping(mapping, keys):
    for key in keys:
        value = mapping.get(key)
        if value is None:
            continue
        if isinstance(value, str):
            if value.strip():
                return value
            continue
        return str(value)
    return ''


def _extract_query(request):
    if request.method == 'GET':
        return _first_value_from_mapping(request.GET, QUERY_KEYS)

    content_type = request.content_type or ''
    if 'application/json' in content_type:
        try:
            payload = json.loads(request.body or '{}')
        except json.JSONDecodeError:
            payload = {}

        if isinstance(payload, str):
            return payload

        if isinstance(payload, dict):
            return _first_value_from_mapping(payload, QUERY_KEYS)

    post_query = _first_value_from_mapping(request.POST, QUERY_KEYS)
    if post_query:
        return post_query

    return (request.body or b'').decode('utf-8', errors='ignore')


def _normalize_query(raw_query):
    normalized = str(raw_query).strip()

    # Some frontends send quoted strings (e.g. 'a' or "a").
    while len(normalized) >= 2 and normalized[0] == normalized[-1] and normalized[0] in {'"', "'"}:
        normalized = normalized[1:-1].strip()

    return normalized


@csrf_exempt
@require_http_methods(['GET', 'POST'])
def search_items(request):
    query = _normalize_query(_extract_query(request))
    if not query:
        return JsonResponse({'query': query, 'results': MOCK_DATA})

    normalized = query.lower()
    matches = [item for item in MOCK_DATA if normalized in item.lower()]

    if matches:
        return JsonResponse({'query': query, 'results': matches})

    return JsonResponse({'query': query, 'results': [query]})
