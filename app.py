#!/usr/bin/env python3
"""Affiche des blagues aléatoires via des API publiques (sans authentification).

API principale : https://official-joke-api.appspot.com
API de secours : https://icanhazdadjoke.com (utilisée si la principale est en panne)
"""
import argparse
import sys
import time

import requests

BASE_URL = "https://official-joke-api.appspot.com"
FALLBACK_URL = "https://icanhazdadjoke.com/"
TIMEOUT = 10  # secondes
RETRIES = 3
JOKE_TYPES = ["general", "knock-knock", "programming", "dad"]


def get_joke_primary(joke_type=None):
    """Interroge Official Joke API, avec quelques tentatives en cas d'erreur."""
    if joke_type:
        url = f"{BASE_URL}/jokes/{joke_type}/random"
    else:
        url = f"{BASE_URL}/random_joke"

    last_exc = None
    for attempt in range(1, RETRIES + 1):
        try:
            response = requests.get(url, timeout=TIMEOUT)
            response.raise_for_status()
            data = response.json()
            # /jokes/<type>/random renvoie une liste d'un élément
            if isinstance(data, list):
                data = data[0]
            return data
        except (requests.exceptions.RequestException, ValueError, IndexError) as exc:
            last_exc = exc
            if attempt < RETRIES:
                time.sleep(attempt)  # 1 s, puis 2 s
    raise last_exc


def get_joke_fallback():
    """Interroge icanhazdadjoke (blague en une seule phrase)."""
    response = requests.get(
        FALLBACK_URL,
        headers={"Accept": "application/json", "User-Agent": "ue19-lab-05"},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    data = response.json()
    return {"type": "dad", "setup": data["joke"], "punchline": None}


def get_joke(joke_type=None):
    """Essaie l'API principale, puis l'API de secours."""
    try:
        return get_joke_primary(joke_type)
    except (requests.exceptions.RequestException, ValueError, IndexError) as exc:
        print(
            f"API principale indisponible ({exc.__class__.__name__}), "
            "utilisation de l'API de secours.",
            file=sys.stderr,
        )
        return get_joke_fallback()


def parse_args():
    parser = argparse.ArgumentParser(
        description="Affiche des blagues aléatoires via une API publique."
    )
    parser.add_argument(
        "-n", "--count", type=int, default=1,
        help="nombre de blagues à afficher (défaut : 1)",
    )
    parser.add_argument(
        "-t", "--type", choices=JOKE_TYPES, default=None,
        help="catégorie de blague (ignorée si l'API de secours est utilisée)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    if args.count < 1:
        print("Erreur : --count doit être >= 1.", file=sys.stderr)
        return 1

    for i in range(args.count):
        try:
            joke = get_joke(args.type)
        except requests.exceptions.Timeout:
            print("Erreur : les API n'ont pas répondu à temps.", file=sys.stderr)
            return 1
        except requests.exceptions.ConnectionError:
            print("Erreur : impossible de joindre les API (réseau ?).", file=sys.stderr)
            return 1
        except requests.exceptions.RequestException as exc:
            print(f"Erreur lors de l'appel aux API : {exc}", file=sys.stderr)
            return 1
        except (ValueError, IndexError, KeyError):
            print("Erreur : réponse inattendue de l'API.", file=sys.stderr)
            return 1

        print(f"[{joke['type']}] {joke['setup']}")
        if joke.get("punchline"):
            print(f"  -> {joke['punchline']}")
        if i < args.count - 1:
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
