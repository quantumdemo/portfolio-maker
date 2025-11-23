import unittest
from app import app
from extensions import db, bcrypt
from models import User, Profile, Project, Post

class UserModelCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        app.config['SECRET_KEY'] = 'a-secret-key'
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite://'
        self.app = app.test_client()
        self.app_context = app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_password_hashing(self):
        password = 'cat'
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        u = User(username='susan', password=hashed_password)
        self.assertFalse(u.password == password)
        self.assertTrue(bcrypt.check_password_hash(u.password, password))

    def test_register(self):
        response = self.app.post('/register', data=dict(
            username='john',
            password='dog',
            confirm_password='dog'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Your account has been created!', response.data)

    def test_login(self):
        self.app.post('/register', data=dict(
            username='john',
            password='dog',
            confirm_password='dog'
        ), follow_redirects=True)
        response = self.app.post('/login', data=dict(
            username='john',
            password='dog'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Portfolio App', response.data)

    def test_profile(self):
        self.app.post('/register', data=dict(
            username='john',
            password='dog',
            confirm_password='dog'
        ), follow_redirects=True)
        self.app.post('/login', data=dict(
            username='john',
            password='dog'
        ), follow_redirects=True)
        response = self.app.post('/profile', data=dict(
            name='John Doe',
            bio='A test bio',
            skills='Python, Flask',
            experience='Software Engineer'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Your profile has been updated!', response.data)

    def test_new_project(self):
        self.app.post('/register', data=dict(
            username='john',
            password='dog',
            confirm_password='dog'
        ), follow_redirects=True)
        self.app.post('/login', data=dict(
            username='john',
            password='dog'
        ), follow_redirects=True)
        response = self.app.post('/project/new', data=dict(
            title='Test Project',
            description='A test project'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Your project has been created!', response.data)

    def test_new_post(self):
        self.app.post('/register', data=dict(
            username='john',
            password='dog',
            confirm_password='dog'
        ), follow_redirects=True)
        self.app.post('/login', data=dict(
            username='john',
            password='dog'
        ), follow_redirects=True)
        response = self.app.post('/post/new', data=dict(
            title='Test Post',
            content='A test post'
        ), follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Your post has been created!', response.data)

if __name__ == '__main__':
    unittest.main(verbosity=2)
