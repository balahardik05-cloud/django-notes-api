from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase
class NotesAPITests(APITestCase):
    def setUp(self):
        self.user=User.objects.create_user("bala",password="testpass123")
        self.other=User.objects.create_user("other",password="testpass123")
        self.token=Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
    def test_create_and_list_note(self):
        r=self.client.post("/api/notes/",{"title":"First","content":"Hello Django"},format="json")
        self.assertEqual(r.status_code,201)
        r=self.client.get("/api/notes/")
        self.assertEqual(r.status_code,200); self.assertEqual(r.data["count"],1)
    def test_search_notes(self):
        self.client.post("/api/notes/",{"title":"Django tips","content":"ORM"},format="json")
        self.client.post("/api/notes/",{"title":"React tips","content":"Hooks"},format="json")
        r=self.client.get("/api/notes/?search=django")
        self.assertEqual(r.data["count"],1)
    def test_user_sees_only_own_notes(self):
        self.client.post("/api/notes/",{"title":"Mine"},format="json")
        self.client.force_authenticate(self.other)
        r=self.client.get("/api/notes/")
        self.assertEqual(r.data["count"],0)
    def test_update_and_delete_note(self):
        r=self.client.post("/api/notes/",{"title":"Old"},format="json")
        nid=r.data["id"]
        r=self.client.patch(f"/api/notes/{nid}/",{"title":"New","is_pinned":True},format="json")
        self.assertEqual(r.status_code,200); self.assertEqual(r.data["title"],"New")
        r=self.client.delete(f"/api/notes/{nid}/")
        self.assertEqual(r.status_code,204)
    def test_unauthenticated_rejected(self):
        self.client.credentials()
        r=self.client.get("/api/notes/")
        self.assertIn(r.status_code,[401,403])
    def test_token_endpoint(self):
        self.client.credentials()
        r=self.client.post("/api/auth/token/",{"username":"bala","password":"testpass123"},format="json")
        self.assertEqual(r.status_code,200); self.assertIn("token",r.data)
