import json
from pathlib import Path

FICHIER_TACHES = Path("taches.json")


def charger_taches() -> list[dict]:
    if not FICHIER_TACHES.exists():
        return []
    try:
        donnees = json.loads(FICHIER_TACHES.read_text(encoding="utf-8"))
        return donnees if isinstance(donnees, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def sauvegarder_taches(taches: list[dict]) -> None:
    FICHIER_TACHES.write_text(
        json.dumps(taches, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def demander_index(taches: list[dict], action: str) -> int | None:
    if not taches:
        print("Aucune tâche disponible.")
        return None
    saisie = input(f"Numéro de la tâche à {action} : ").strip()
    if not saisie.isdigit():
        print("Numéro invalide : veuillez saisir un entier.")
        return None
    index = int(saisie) - 1
    if index < 0 or index >= len(taches):
        print("Numéro de tâche inexistant.")
        return None
    return index


def ajouter_tache(taches: list[dict]) -> None:
    titre = input("Titre de la tâche : ").strip()
    if not titre:
        print("Le titre ne peut pas être vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    sauvegarder_taches(taches)
    print("Tâche ajoutée.")


def afficher_taches(taches: list[dict]) -> None:
    if not taches:
        print("Aucune tâche enregistrée.")
        return
    for i, tache in enumerate(taches, start=1):
        etat = "Terminée" if tache.get("terminee") else "À faire"
        print(f"{i}. [{etat}] {tache.get('titre', '')}")


def rechercher_taches(taches: list[dict]) -> None:
    motif = input("Mot-clé à rechercher : ").strip().lower()
    resultats = [
        (i, t)
        for i, t in enumerate(taches, start=1)
        if motif in t.get("titre", "").lower()
    ]
    if not resultats:
        print("Aucune tâche correspondante.")
        return
    for i, tache in resultats:
        etat = "Terminée" if tache.get("terminee") else "À faire"
        print(f"{i}. [{etat}] {tache.get('titre', '')}")


def modifier_tache(taches: list[dict]) -> None:
    index = demander_index(taches, "modifier")
    if index is None:
        return
    nouveau_titre = input("Nouveau titre : ").strip()
    if not nouveau_titre:
        print("Modification annulée : le titre ne peut pas être vide.")
        return
    taches[index]["titre"] = nouveau_titre
    sauvegarder_taches(taches)
    print("Tâche modifiée.")


def supprimer_tache(taches: list[dict]) -> None:
    index = demander_index(taches, "supprimer")
    if index is None:
        return
    titre = taches[index].get("titre", "")
    confirmation = input(f"Confirmer la suppression de « {titre} » (o/n) ? ").strip().lower()
    if confirmation == "o":
        taches.pop(index)
        sauvegarder_taches(taches)
        print("Tâche supprimée.")
    else:
        print("Suppression annulée.")


def marquer_terminee(taches: list[dict]) -> None:
    index = demander_index(taches, "marquer comme terminée")
    if index is None:
        return
    taches[index]["terminee"] = True
    sauvegarder_taches(taches)
    print("Tâche marquée comme terminée.")


def menu() -> None:
    taches = charger_taches()
    while True:
        print("\n--- Gestionnaire de tâches (V2) ---")
        print("1. Ajouter")
        print("2. Afficher")
        print("3. Rechercher")
        print("4. Modifier")
        print("5. Supprimer")
        print("6. Marquer comme terminée")
        print("7. Quitter")

        choix = input("Choix : ").strip()
        if choix == "1":
            ajouter_tache(taches)
        elif choix == "2":
            afficher_taches(taches)
        elif choix == "3":
            rechercher_taches(taches)
        elif choix == "4":
            modifier_tache(taches)
        elif choix == "5":
            supprimer_tache(taches)
        elif choix == "6":
            marquer_terminee(taches)
        elif choix == "7":
            sauvegarder_taches(taches)
            print("Au revoir.")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu()