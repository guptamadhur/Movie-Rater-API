from rest_framework.test import APITestCase

from .models import Movie, Rating


class RatingTests(APITestCase):
    def test_token_and_rating_lifecycle(self):
        movie = Movie.objects.create(title="Arrival", description="Drama")
        url = f"/api/movies/{movie.pk}/rate_movie/"
        self.assertEqual(self.client.get("/api/movies/").status_code, 401)
        account = {"username": "viewer", "password": "test-only-password"}
        self.assertEqual(self.client.post("/api/users/", account).status_code, 201)
        token = self.client.post("/auth/", account).data["token"]
        self.client.credentials(HTTP_AUTHORIZATION="Token " + token)
        self.assertEqual(self.client.post(url, {}).status_code, 400)
        for stars in (3, 5):
            response = self.client.post(url, {"stars": stars})
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.data["result"]["stars"], stars)
        self.assertEqual(Rating.objects.count(), 1)
        self.assertEqual(self.client.get(f"/api/movies/{movie.pk}/").data["avg_rating"], 5)
