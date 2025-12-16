import requests
import csv
import sys
import time
import re

# =========================
# CONFIGURACIÓN
# =========================

USERS_URL = "https://jsonplaceholder.typicode.com/users"
POSTS_URL = "https://jsonplaceholder.typicode.com/posts"
OUTPUT_FILE = "reporte_posts.csv"

# Palabras a buscar en el título
KEYWORDS = ["qui", "et", "ea"]

# Modo de filtrado:
# 0 → buscar la cadena dentro del texto (ej: "qui" dentro de "quia")
# 1 → buscar la palabra exacta (ej: "qui" como palabra sola)
FILTER_MODE = 1


# =========================
# FUNCIONES
# =========================

def fetch_api(url, retries=3, delay=1):
    """Consume una API con reintentos simples"""
    for attempt in range(retries):
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f" Error al consumir {url} (intento {attempt + 1}): {e}")
            time.sleep(delay)
    return None


def title_contains_keyword(title, mode=0):
    """
    Verifica si el título cumple el criterio de filtrado.

    mode = 0 → busca la cadena dentro del texto
    mode = 1 → busca la palabra exacta
    """
    title = title.lower()

    # MODO 0: coincidencia por cadena
    if mode == 0:
        for word in KEYWORDS:
            if word in title:
                return True
        return False

    # MODO 1: coincidencia por palabra exacta
    elif mode == 1:
        for word in KEYWORDS:
            if re.search(rf"\b{word}\b", title):
                return True
        return False

    else:
        raise ValueError("Modo inválido. Usa 0 o 1.")


# =========================
# MAIN
# =========================

def main():
    users = fetch_api(USERS_URL)
    posts = fetch_api(POSTS_URL)

    if not users or not posts:
        print(" No se pudieron obtener datos de las APIs.")
        sys.exit(1)

    # Crear diccionario de usuarios por ID
    users_by_id = {
        user["id"]: {
            "name": user["name"],
            "company": user.get("company", {}).get("name", "")
        }
        for user in users
    }

    rows = []

    for post in posts:
        if title_contains_keyword(post["title"], FILTER_MODE):
            user = users_by_id.get(post["userId"])
            if not user:
                continue

            rows.append([
                post["userId"],
                user["name"],
                user["company"],
                post["id"],
                post["title"],
                post["body"]
            ])

    if not rows:
        print(" No hay posts que cumplan el criterio.")
        sys.exit(0)

    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "user_id",
            "user_name",
            "company_name",
            "post_id",
            "post_title",
            "post_body"
        ])
        writer.writerows(rows)

    print(
        f" Archivo '{OUTPUT_FILE}' generado correctamente\n"
        f"   Registros: {len(rows)}\n"
        f"   Modo de filtrado: {FILTER_MODE}"
    )


if __name__ == "__main__":
    main()
