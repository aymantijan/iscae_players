# ISCAE Players Database

Plateforme web de gestion et d'affichage des données des joueurs de la ligue ISCAE, inspirée par PES Master.

## Fonctionnalités

- 📊 **Base de données complète** des joueurs ISCAE
- 🔍 **Recherche et filtrage** par équipe, poste, et nom
- ⭐ **Attributs style PES** : Vitesse, Tir, Passe, Dribble, Défense, Physique
- 📈 **Statistiques détaillées** par saison
- 🎨 **Interface intuitive** inspirée par PES Master
- 👨‍💼 **Panneau d'administration** Django pour gérer les données

## Stack Technologique

- **Backend** : Django 4.2 + Python 3.9+
- **Frontend** : Bootstrap 5 + HTML/CSS
- **Database** : SQLite (développement) / PostgreSQL (production)
- **ORM** : Django ORM

## Installation Rapide

### 1. Créer un environnement virtuel

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Initialiser la base de données

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 4. Lancer le serveur

```bash
python manage.py runserver
```

Accédez à : http://localhost:8000

## Utilisation

### Interface publique
- **Liste des joueurs** : http://localhost:8000/
- **Détail d'un joueur** : http://localhost:8000/joueur/<nom-joueur>/
- **Équipes** : http://localhost:8000/equipes/

### Panneau d'administration
- http://localhost:8000/admin/ (avec compte superutilisateur)

## Structure du projet

```
iscae_players/
├── manage.py
├── requirements.txt
├── README.md
├── iscae_players/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── players/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── apps.py
└── templates/
    ├── base.html
    └── players/
        ├── player_list.html
        ├── player_detail.html
        └── team_list.html
```

## Modèles de données

### Player (Joueur)
- Informations personnelles
- Données physiques (hauteur, poids)
- Attributs PES (0-100) : PAC, TIR, PAS, DRI, DEF, PHY
- Image du joueur

### Team (Équipe)
- Nom, slug, badge
- Ville, année de fondation

### Season (Saison)
- Année de saison
- Dates de début et fin

### PlayerStatistics (Statistiques)
- Statistiques par saison (buts, passes, etc.)

## Support

Pour toute question, consultez la documentation Django ou contactez l'équipe ISCAE.

© 2024 ISCAE. Tous droits réservés.
