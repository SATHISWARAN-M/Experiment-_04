from pathlib import Path
from django.http import FileResponse


def timetable_view(request):
    html_path = Path(__file__).resolve().parent / 'static' / 'timetable.html'
    return FileResponse(open(html_path, 'rb'), content_type='text/html; charset=utf-8')
