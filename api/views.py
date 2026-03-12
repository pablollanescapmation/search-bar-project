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


def _extract_query(request):
    if request.method == 'GET':
        return request.GET.get('q', '')

    try:
        payload = json.loads(request.body or '{}')
    except json.JSONDecodeError:
        return ''

    return payload.get('query', '')


@csrf_exempt
@require_http_methods(['GET', 'POST'])
def search_items(request):
    query = str(_extract_query(request)).strip()
    if not query:
        return JsonResponse({'query': query, 'results': MOCK_DATA})

    normalized = query.lower()
    matches = [item for item in MOCK_DATA if normalized in item.lower()]

    if matches:
        return JsonResponse({'query': query, 'results': matches})

    return JsonResponse({'query': query, 'results': [query]})
