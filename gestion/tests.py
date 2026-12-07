from django.test import TestCase
from django.urls import reverse


class NavigationTests(TestCase):
    def test_dashboard_cards_link_to_their_matching_lists(self):
        response = self.client.get(reverse("gestion:inicio"))

        self.assertContains(
            response,
            f'href="{reverse("gestion:listar_disenadores")}"',
        )
        self.assertContains(
            response,
            f'href="{reverse("gestion:listar_museos")}"',
        )
        self.assertContains(
            response,
            f'href="{reverse("gestion:listar_modulos")}"',
        )
        self.assertContains(response, "Ver diseñadores")

    def test_sidebar_items_open_their_matching_management_lists(self):
        for route_name in (
            "gestion:listar_disenadores",
            "gestion:listar_museos",
            "gestion:listar_modulos",
        ):
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(
                    response,
                    f'href="{reverse(route_name)}"',
                )
