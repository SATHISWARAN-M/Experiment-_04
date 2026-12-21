EX-04 Slot Time Table using CSS and HTML

AIM

To write an HTML webpage to display the slot timetable using CSS and Django.

ALGORITHM

STEP 1
Create a Django project (`timetable_project`) and configure `ALLOWED_HOSTS = ['*']`.

STEP 2
Create an app (`timetable`) inside the Django project and register it in `INSTALLED_APPS`.

STEP 3
Create a `static` folder under the `timetable` app and add `timetable.html` along with `logo.png`.

STEP 4
Create a styled timetable using the `<table>`, `<tr>`, `<th>`, and `<td>` tags with `rowspan` for the Lunch break.

STEP 5
Add the course schedule and course details table.

STEP 6
Execute the program using the `runserver` command.

PROGRAM

- Project: `timetable_project/`
- App: `timetable/`
- View: `timetable_project/timetable/views.py`
- URLs: `timetable_project/timetable_project/urls.py`
- HTML/CSS Page: `timetable_project/timetable/static/timetable.html`
- Logo Asset: `timetable_project/timetable/static/logo.png`

### `timetable_project/timetable/views.py`
```python
from pathlib import Path
from django.http import FileResponse


def timetable_view(request):
    html_path = Path(__file__).resolve().parent / 'static' / 'timetable.html'
    return FileResponse(open(html_path, 'rb'), content_type='text/html; charset=utf-8')
```

### `timetable_project/timetable_project/urls.py`
```python
from django.contrib import admin
from django.urls import path
from timetable import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.timetable_view, name='timetable'),
]
```

OUTPUT
<img width="1908" height="969" alt="image" src="https://github.com/user-attachments/assets/7fdd29f1-bd19-4d2b-a5c5-68b92e60efd0" />

Run the development server from `timetable_project/`:
```powershell
python manage.py runserver
```

Open in browser:
- `http://127.0.0.1:8000/` (Slot Time Table page)
- `http://127.0.0.1:8000/static/timetable.html` (Direct static file)

Displays the styled Saveetha Engineering College Slot Time Table for **SATHISWARAN M (26008745)** with color-coded slots, vertical Lunch Break (`rowspan="6"`), and a Course Details reference table.

RESULT

The program for creating slot timetable using basic HTML tags and CSS is executed successfully.
