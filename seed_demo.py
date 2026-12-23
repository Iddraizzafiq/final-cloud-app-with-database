"""Create a practice course with three questions. Run via manage.py shell."""
from onlinecourse.models import Course, Lesson, Question, Choice

course, _ = Course.objects.get_or_create(name="Django Fundamentals", defaults={
    "description": "Learn how Django connects stored data, requests and HTML pages.",
    "image": "course_images/django.png",
})
items = [
    ("Models", "Models describe database records and fields.",
     "Which Django component defines the structure of stored data?", ["Model", "Template", "URL pattern"]),
    ("Views", "A view accepts a request and returns a response.",
     "Which component handles a request and returns a response?", ["View", "Migration", "Form field"]),
    ("Templates", "Templates combine HTML with values supplied by a view.",
     "Which component renders dynamic HTML using context data?", ["Template", "Database index", "Middleware"]),
]
for order, (title, content, text, options) in enumerate(items, 1):
    Lesson.objects.get_or_create(course=course, order=order, defaults={"title": title, "content": content})
    question, _ = Question.objects.get_or_create(course=course, text=text, defaults={"grade": 10})
    for option in sorted(options):
        Choice.objects.get_or_create(question=question, text=option, defaults={"is_correct": option == options[0]})
