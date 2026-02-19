from django.http import HttpResponse
from django.shortcuts import redirect
from .models import TextRecord

# Home page with form
def home(request):
    content = """
    <h1>Text Records App</h1>
    <form action="/add/" method="get">
        <label>Enter text:</label>
        <input type="text" name="text" placeholder="Type here..." required>
        <button type="submit">Add Record</button>
    </form>
    <p>Or view all records:</p>
    <a href="/show/">Show Records</a>
    """
    return HttpResponse(content)

# /add/ endpoint
def add_record(request):
    text = request.GET.get('text', 'Default Text')
    record = TextRecord(content=text)
    record.save()
    # Redirect back to home page after adding
    return redirect('/')

# /show/ endpoint
def show_records(request):
    records = TextRecord.objects.all()
    content = "<h1>Stored Records</h1><ul>"
    for r in records:
        content += f"<li>{r.content}</li>"
    content += "</ul>"
    content += '<p><a href="/">Go back home</a></p>'
    return HttpResponse(content)
