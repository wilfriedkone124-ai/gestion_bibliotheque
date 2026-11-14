# Gestion de bibliothèque

Application Django de gestion des catégories et des livres, avec une base SQLite locale.

Depuis le dossier `config`, initialisez la base et démarrez le serveur :

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Le catalogue public est disponible à `/livres/` (la racine du site y redirige). La connexion d'administration est disponible à l'adresse `/admin/` (par exemple `http://127.0.0.1:8000/admin/`). Les catégories courantes (roman, poésie, théâtre, etc.) sont ajoutées automatiquement par les migrations. Connectez-vous avec un compte administrateur pour ajouter, modifier ou supprimer les livres. Les visiteurs non administrateurs ne voient pas les commandes de gestion et ne peuvent pas les utiliser.

La base est créée dans `config/db.sqlite3`.