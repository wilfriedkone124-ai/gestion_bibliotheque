from django.db import migrations


DEFAULT_CATEGORIES = (
    "Roman",
    "Poésie",
    "Théâtre",
    "Science-fiction",
    "Policier",
    "Jeunesse",
    "Histoire",
    "Essai",
    "Bande dessinée",
)


def create_default_categories(apps, schema_editor):
    Categorie = apps.get_model("gestion_bibliotheque", "Categorie")
    for nom in DEFAULT_CATEGORIES:
        Categorie.objects.get_or_create(nom=nom)


class Migration(migrations.Migration):

    dependencies = [
        ("gestion_bibliotheque", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_default_categories, migrations.RunPython.noop),
    ]
