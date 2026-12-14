from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Student

User = get_user_model()


class StudentManagementTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='learner', password='StrongPass!234')
        self.student = Student.objects.create(
            name='Anita Rao',
            roll_number='CS-101',
            email='anita@example.com',
            department='Computer Science',
            year=2,
            phone_number='9876543210',
        )

    def test_student_pages_require_login(self):
        for url in (
            reverse('students:dashboard'),
            reverse('students:student_create'),
            reverse('students:student_detail', args=[self.student.pk]),
            reverse('students:student_update', args=[self.student.pk]),
            reverse('students:student_delete', args=[self.student.pk]),
        ):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertRedirects(response, f'{reverse("students:login")}?next={url}')

    def test_registration_hashes_password_and_logs_user_in(self):
        response = self.client.post(
            reverse('students:register'),
            {
                'username': 'newuser',
                'email': 'newuser@example.com',
                'password1': 'LongUniquePass!987',
                'password2': 'LongUniquePass!987',
            },
        )
        user = User.objects.get(username='newuser')
        self.assertTrue(user.check_password('LongUniquePass!987'))
        self.assertNotEqual(user.password, 'LongUniquePass!987')
        self.assertRedirects(response, reverse('students:dashboard'))

    def test_registration_rejects_duplicate_username(self):
        response = self.client.post(
            reverse('students:register'),
            {
                'username': self.user.username,
                'email': 'new-email@example.com',
                'password1': 'LongUniquePass!987',
                'password2': 'LongUniquePass!987',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(User.objects.count(), 1)
        self.assertTrue(response.context['form'].errors)

    def test_login_accepts_valid_credentials(self):
        response = self.client.post(
            reverse('students:login'),
            {'username': 'learner', 'password': 'StrongPass!234'},
        )
        self.assertRedirects(response, reverse('students:dashboard'))
        self.assertIn('_auth_user_id', self.client.session)

    def test_login_rejects_invalid_credentials(self):
        response = self.client.post(
            reverse('students:login'),
            {'username': 'learner', 'password': 'incorrect'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn('__all__', response.context['form'].errors)
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_duplicate_roll_number_is_rejected(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse('students:student_create'),
            {
                'name': 'Another Student',
                'roll_number': self.student.roll_number,
                'email': 'another@example.com',
                'department': 'Mathematics',
                'year': 1,
                'phone_number': '9876543211',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 1)
        self.assertContains(response, 'Student with this Roll number already exists.')

    def test_invalid_phone_number_is_rejected(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse('students:student_create'),
            {
                'name': 'Another Student',
                'roll_number': 'CS-102',
                'email': 'another@example.com',
                'department': 'Mathematics',
                'year': 1,
                'phone_number': '12345676',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 1)
        self.assertContains(response, 'Enter a valid 10-digit Indian mobile number')

    def test_empty_student_submission_shows_required_errors(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse('students:student_create'), {})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required.')
        self.assertEqual(Student.objects.count(), 1)

    def test_search_matches_name_or_roll_number(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('students:dashboard'), {'q': 'CS-10'})
        self.assertContains(response, 'Anita Rao')
        response = self.client.get(reverse('students:dashboard'), {'q': 'does-not-match'})
        self.assertNotContains(response, 'Anita Rao')

    def test_delete_requires_post_and_removes_student(self):
        self.client.force_login(self.user)
        detail_url = reverse('students:student_delete', args=[self.student.pk])
        self.assertEqual(self.client.get(detail_url).status_code, 200)
        self.assertEqual(self.client.post(detail_url).status_code, 302)
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())

    def test_student_can_be_created_and_updated(self):
        self.client.force_login(self.user)
        student_data = {
            'name': 'Ravi Kumar',
            'roll_number': 'CS-202',
            'email': 'ravi@example.com',
            'department': 'Computer Science',
            'year': 1,
            'phone_number': '9876543212',
        }
        response = self.client.post(reverse('students:student_create'), student_data)
        student = Student.objects.get(roll_number='CS-202')
        self.assertRedirects(response, reverse('students:student_detail', args=[student.pk]))

        student_data['name'] = 'Ravi K.'
        response = self.client.post(
            reverse('students:student_update', args=[student.pk]),
            student_data,
        )
        student.refresh_from_db()
        self.assertEqual(student.name, 'Ravi K.')
        self.assertRedirects(response, reverse('students:student_detail', args=[student.pk]))
