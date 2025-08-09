from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>Employee Management System</h1>
        <p>Welcome! Use the following links:</p>
        <ul>
            <li><a href='/api/'>API Endpoints</a></li>
            <li><a href='/swagger/'>API Documentation (Swagger)</a></li>
        </ul>
    """)
