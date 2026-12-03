from django.test import TestCase
from django.urls import reverse
from django.templatetags.static import static

from .models import Usuario


class HomeLoginTests(TestCase):
    def test_home_redirects_anonymous_visitors_to_login(self):
        response = self.client.get(reverse("home"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('home')}",
        )

    def test_store_route_redirects_anonymous_visitors_to_login(self):
        response = self.client.get(reverse("inicio"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('inicio')}",
        )

    def test_login_returns_user_to_the_requested_home(self):
        Usuario.objects.create_user(username="rider", password="valid-password")

        response = self.client.post(
            reverse("login"),
            {
                "username": "rider",
                "password": "valid-password",
                "next": reverse("home"),
            },
        )

        self.assertRedirects(response, reverse("home"))

    def test_login_displays_the_welcome_image_and_existing_fields(self):
        response = self.client.get(reverse("login"))

        self.assertContains(response, static("motosapp/images/login-welcome.png"))
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')

    def test_home_displays_a_csrf_protected_logout_form(self):
        user = Usuario.objects.create_user(username="rider", password="valid-password")
        self.client.force_login(user)

        response = self.client.get(reverse("home"))

        self.assertContains(response, 'action="/logout/"')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, "Cerrar sesión")

    def test_logout_ends_the_session_and_redirects_to_login(self):
        user = Usuario.objects.create_user(username="rider", password="valid-password")
        self.client.force_login(user)

        response = self.client.post(reverse("logout"))

        self.assertRedirects(
            response, reverse("home"), fetch_redirect_response=False
        )
        response = self.client.get(reverse("home"))
        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('home')}",
        )

    def test_catalog_shows_the_arasaka_ninja_with_its_local_image(self):
        user = Usuario.objects.create_user(username="rider", password="valid-password")
        self.client.force_login(user)

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Esta moto, creada por Arasaka")
        self.assertContains(response, static("motosapp/images/neon-moto.jpg"))

    def test_catalog_shows_the_emperor_bike_with_its_local_image(self):
        user = Usuario.objects.create_user(username="rider", password="valid-password")
        self.client.force_login(user)

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Moto táctica del Emperador")
        self.assertContains(response, "castigar al traidor y matar al xenos")
        self.assertContains(response, static("motosapp/images/moto-emperador.jpg"))

    def test_catalog_shows_the_waaagh_bike_with_its_local_image(self):
        user = Usuario.objects.create_user(username="rider", password="valid-password")
        self.client.force_login(user)

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Moto para el Waaagh!")
        self.assertContains(response, "el rojo hace que las cosas vayan más rápido")
        self.assertContains(response, static("motosapp/images/moto-waaagh.png"))

    def test_catalog_shows_the_corcel_with_its_local_image(self):
        user = Usuario.objects.create_user(username="rider", password="valid-password")
        self.client.force_login(user)

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Corcel de hierro")
        self.assertContains(response, "Cada motocicleta es una obra de ingenio")
        self.assertContains(response, static("motosapp/images/corcel-de-hierro.png"))
