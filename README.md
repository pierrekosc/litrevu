# LITRevu

LITRevu est une application web, faite avec Django, pour **demander et publier des critiques de livres ou d'articles**.

- Un utilisateur crée un **billet** pour demander une critique.
- Les autres répondent avec une **critique** : un titre, une note de 0 à 5 et un commentaire.
- Chacun **suit** d'autres utilisateurs, et voit leurs posts dans son **flux**.

Projet réalisé dans le cadre de la formation OpenClassrooms « Développeur d'application Python ».

## Fonctionnalités

| Page | Ce qu'on peut faire |
|---|---|
| Accueil | Se connecter, ou aller à l'inscription |
| Inscription | Créer un compte |
| Flux | Voir ses posts, ceux des personnes suivies et les critiques reçues, du plus récent au plus ancien |
| Demander une critique | Créer un billet, avec une image si on le souhaite |
| Créer une critique | Répondre à un billet, ou créer un billet et sa critique en une seule fois |
| Posts | Voir, modifier et supprimer ses billets et ses critiques |
| Abonnements | Suivre un utilisateur par son nom, se désabonner, voir ses abonnés |

Un visiteur non connecté n'a accès qu'aux pages de connexion et d'inscription.

## Installation

Il faut **Python 3.10 ou plus récent** et **Git**.
Les commandes ci-dessous sont pour macOS et Linux. Pour Windows, voir les remarques.

### 1. Récupérer le projet

```bash
git clone https://github.com/pierrekosc/litrevu.git
cd litrevu
```

### 2. Créer et activer l'environnement virtuel

```bash
python3 -m venv venv
source venv/bin/activate
```

Sous Windows : `python -m venv venv`, puis `venv\Scripts\activate`.

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Créer la clé secrète

La clé secrète de Django n'est pas publiée sur GitHub. Chaque installation a la sienne, rangée dans un fichier `.env`.

```bash
cp .env.example .env
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copiez la clé affichée, puis collez-la dans le fichier `.env`, à la place de `remplacez-moi` :

```
DJANGO_SECRET_KEY=la-clé-que-vous-venez-de-générer
```

Sous Windows, remplacez `cp` par `copy`.

### 5. Lancer le site

```bash
python manage.py runserver
```

Ouvrez **http://127.0.0.1:8000/** dans votre navigateur.

La base de données `db.sqlite3` est fournie avec des données de test : il n'y a **pas** besoin de lancer `migrate`.

## Comptes de test

| Nom d'utilisateur | Mot de passe | Remarque |
|---|---|---|
| `admin` | `admin1234` | Super-utilisateur : il a aussi accès à `/admin/` |
| `camille` | `Litrevu2026!` | |
| `hugo` | `Litrevu2026!` | |
| `lina` | `Litrevu2026!` | |

Ces comptes sont faits pour tester en local. Ne les utilisez jamais sur un vrai site.

## Vérifier le code (PEP8)

Le projet suit la PEP8. Pour le vérifier avec flake8 (réglages dans le fichier `.flake8`) :

```bash
flake8
```

Aucun message = aucune erreur.

## Organisation du projet

```
litrevu/
├── authentication/   inscription, connexion, modèle User
├── reviews/          billets, critiques, abonnements, flux
├── litrevu/          réglages (settings.py) et adresses (urls.py)
├── templates/        gabarit commun (base.html)
├── static/css/       feuille de style, écrite à la main
├── media/            images envoyées avec les billets
└── db.sqlite3        base de données avec les données de test
```
