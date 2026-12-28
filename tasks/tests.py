from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskListTests(TestCase):
    def test_homepage_displays_tasks(self):
        Task.objects.create(title="Write tests")
        response = self.client.get(reverse("task_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Write tests")

    def test_create_task(self):
        response = self.client.post(reverse("task_list"), {"title": "New task"})
        self.assertRedirects(response, reverse("task_list"))
        self.assertTrue(Task.objects.filter(title="New task").exists())

    def test_toggle_task(self):
        task = Task.objects.create(title="Toggle me")
        response = self.client.post(reverse("toggle_task", args=[task.pk]))
        task.refresh_from_db()
        self.assertRedirects(response, reverse("task_list"))
        self.assertTrue(task.completed)

    def test_filter_completed_tasks(self):
        Task.objects.create(title="Done", completed=True)
        Task.objects.create(title="Still to do")
        response = self.client.get(reverse("task_list"), {"status": "completed"})
        self.assertContains(response, "Done")
        self.assertNotContains(response, "Still to do")
