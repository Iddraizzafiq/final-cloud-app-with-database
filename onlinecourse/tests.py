from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Course, Enrollment, Question, Choice, Submission


class ExamTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("student")
        self.client.force_login(self.user)
        self.course = Course.objects.create(name="Test")
        Enrollment.objects.create(user=self.user, course=self.course)
        question = Question.objects.create(course=self.course, text="Pick two", grade=4)
        self.ids = [Choice.objects.create(question=question, text=str(i), is_correct=i < 2).pk
                    for i in range(3)]
        self.url = reverse("onlinecourse:submit", args=[self.course.pk])

    def test_exact_match_required(self):
        for choices, expected in [(self.ids[:2], 100), (self.ids, 0), (self.ids[:1], 0), ([], 0)]:
            response = self.client.post(self.url, {"choice": choices}, follow=True)
            self.assertEqual(response.context["score"], expected)

    def test_foreign_choice(self):
        other = Course.objects.create(name="Other")
        q = Question.objects.create(course=other, text="Other")
        choice = Choice.objects.create(question=q, text="Outside")
        self.assertEqual(self.client.post(self.url, {"choice": choice.pk}).status_code, 400)
        self.assertFalse(Submission.objects.exists())

    def test_results_private(self):
        result = self.client.post(self.url, {"choice": self.ids[:2]})
        self.client.force_login(User.objects.create_user("other"))
        self.assertEqual(self.client.get(result.url).status_code, 404)
        self.assertEqual(self.client.post(self.url).status_code, 404)
