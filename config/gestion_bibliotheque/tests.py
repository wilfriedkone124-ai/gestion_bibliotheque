from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Categorie, Livre


class LivreViewsTests(TestCase):
    def setUp(self):
        self.categorie, _ = Categorie.objects.get_or_create(nom="Roman")

    def connect_admin(self):
        admin = get_user_model().objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="mot-de-passe",
        )
        self.client.force_login(admin)

    def test_catalogue_is_displayed(self):
        response = self.client.get(reverse("livre_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Catalogue des livres")

    def test_homepage_redirects_to_catalogue(self):
        response = self.client.get(reverse("accueil"))

        self.assertRedirects(response, reverse("livre_list"))

    def test_default_categories_are_available_to_admin(self):
        self.connect_admin()
        response = self.client.get(reverse("livre_create"))

        self.assertContains(response, "Roman")
        self.assertContains(response, "Poésie")
        self.assertContains(response, "Théâtre")

    def test_public_catalogue_hides_management_actions(self):
        response = self.client.get(reverse("livre_list"))

        self.assertNotContains(response, "Administration")
        self.assertNotContains(response, "Ajouter un livre")
        self.assertNotContains(response, "Modifier")
        self.assertNotContains(response, "Supprimer")

    def test_non_staff_cannot_add_books(self):
        response = self.client.post(
            reverse("livre_create"),
            {
                "titre": "Livre interdit",
                "auteur": "Auteur",
                "categorie": self.categorie.pk,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Livre.objects.filter(titre="Livre interdit").exists())

        alpha = get_user_model().objects.create_user(
            username="alpha",
            password="mot-de-passe",
        )
        self.client.force_login(alpha)

        self.assertEqual(self.client.get(reverse("livre_create")).status_code, 403)
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 302)

    def test_staff_can_access_category_admin_and_see_empty_category_help(self):
        Categorie.objects.all().delete()
        self.connect_admin()

        response = self.client.get(reverse("livre_create"))

        self.assertContains(response, "Créer une catégorie")
        self.assertEqual(
            self.client.get(reverse("admin:gestion_bibliotheque_categorie_add")).status_code,
            200,
        )

    def test_staff_can_see_book_edit_and_delete_actions(self):
        livre = Livre.objects.create(
            titre="Le livre",
            auteur="Auteur",
            categorie=self.categorie,
        )
        self.connect_admin()

        response = self.client.get(reverse("livre_list"))

        self.assertContains(response, reverse("livre_update", args=[livre.pk]))
        self.assertContains(response, reverse("livre_delete", args=[livre.pk]))

    def test_livre_can_be_created(self):
        self.connect_admin()
        response = self.client.post(
            reverse("livre_create"),
            {
                "titre": "Le livre",
                "auteur": "Auteur",
                "categorie": self.categorie.pk,
                "disponible": "on",
            },
        )

        self.assertRedirects(response, reverse("livre_list"))
        self.assertTrue(Livre.objects.filter(titre="Le livre", auteur="Auteur").exists())

    def test_availability_can_only_be_toggled_with_post(self):
        self.connect_admin()
        livre = Livre.objects.create(
            titre="Le livre",
            auteur="Auteur",
            categorie=self.categorie,
        )
        url = reverse("livre_toggle", args=[livre.pk])

        self.assertEqual(self.client.get(url).status_code, 405)
        response = self.client.post(url)

        self.assertRedirects(response, reverse("livre_detail", args=[livre.pk]))
        livre.refresh_from_db()
        self.assertFalse(livre.disponible)
