from django.http import HttpResponse


def index(request):
    return HttpResponse("Welcome to the Local Library catalog!")

# Temporary test comment for part2 commit
