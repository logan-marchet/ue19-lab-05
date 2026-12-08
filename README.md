# ue19-lab-05

Petite application Python 3 qui utilise la librairie [requests](https://docs.python-requests.org/en/latest/index.html)
pour interroger l'API publique [Official Joke API](https://official-joke-api.appspot.com/)
(gratuite, sans clé d'API) et afficher des blagues dans le terminal.

## Fonctionnalités

- Affiche une blague aléatoire (setup + punchline).
- Option `-n / --count` : affiche plusieurs blagues.
- Option `-t / --type` : choisit une catégorie (`general`, `knock-knock`, `programming`, `dad`).
- Gestion des erreurs réseau (timeout, connexion, réponse invalide).

## Prérequis

- Python 3.9 ou supérieur **ou** Docker.

## Installation et lancement en local

```bash
git clone https://github.com/<votre-compte>/ue19-lab-05.git
cd ue19-lab-05

python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt

python app.py                    # une blague aléatoire
python app.py -n 3               # trois blagues
python app.py -t programming     # une blague de programmation
python app.py --help
```

## Lancement avec Docker

```bash
docker build -t ue19-lab-05 .

docker run --rm ue19-lab-05                       # une blague aléatoire
docker run --rm ue19-lab-05 -n 3 -t programming   # options passées à app.py
```

## Exemple de sortie

```
[programming] Why do programmers prefer dark mode?
  -> Because light attracts bugs.
```

## Structure du projet

| Fichier            | Rôle                                         |
|--------------------|----------------------------------------------|
| `app.py`           | Programme qui interroge l'API                |
| `requirements.txt` | Dépendances Python (`requests`)              |
| `Dockerfile`       | Image du conteneur qui exécute `app.py`      |

## API utilisée

- `GET https://official-joke-api.appspot.com/random_joke`
- `GET https://official-joke-api.appspot.com/jokes/<type>/random`
