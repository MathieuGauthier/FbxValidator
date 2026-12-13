
from maya import cmds

from fbx_validator import checks, fixes

# ---------------- Outils communs ----------------

def get_meshes():
    # Retourne les meshes sélectionnés, ou lève une erreur si rien n'est sélectionné
    meshes = checks.get_selected_meshes()
    if not meshes:
        raise ValueError("Sélectionne au moins un mesh dans la scène.")
    return meshes

def get_transforms():
    # Retourne tous les objets sélectionnés (meshes et groupes), ou lève une erreur
    objects = checks.get_selected_transforms()
    if not objects:
        raise ValueError("Sélectionne au moins un objet dans la scène.")
    return objects

def select_nodes(nodes):
    # Sélectionne les objets (utilisé après l'import)
    cmds.select(nodes)

# ---------------- Validation ----------------

def run_validation(settings):
    # Lance les vérifications cochées sur chaque objet sélectionné
    objects = get_transforms()

    if not (settings["vertex"] or settings["ngons"] or settings["scale"] or settings["name"]):
        raise ValueError("Coche au moins une vérification.")

    if settings["name"] and not (settings["prefix"] or settings["suffix"]):
        raise ValueError("Pour vérifier le nom, entre un préfixe ou un suffixe.")

    results = []
    for obj in objects:
        # Ces vérifications ont besoin de géométrie : seulement pour les meshes
        if checks.is_mesh(obj):
            if settings["vertex"]:
                results.append((obj, checks.check_vertex_count(obj, settings["max_vertices"])))
            if settings["ngons"]:
                results.append((obj, checks.check_ngons(obj)))
            if settings["scale"]:
                results.append((obj, checks.check_scale(obj)))

        # Le nom se vérifie sur tous les objets, groupes compris
        if settings["name"]:
            results.append((obj, checks.check_name(obj, settings["prefix"], settings["suffix"])))

    if not results:
        raise ValueError(
            "Ces vérifications ne s'appliquent pas aux groupes. "
            "Sélectionne un mesh, ou coche la vérification du nom."
        )
    return results


# ---------------- Nommage et couleur ----------------

def run_naming(settings):
    # Renomme les objets sélectionnés (meshes et groupes) et les colore si demandé
    objects = get_transforms()

    color = None
    if settings["use_color"]:
        color = settings["color"]

    if not (settings["new_name"] or settings["prefix"] or settings["suffix"] or color):
        raise ValueError("Entre un nom, un préfixe, un suffixe ou coche la couleur.")

    return fixes.apply_naming(
        objects, settings["new_name"], settings["prefix"], settings["suffix"],
        color, settings["numbering"],
    )

# ---------------- Scale ----------------

def run_freeze_scale():
    # Gèle le scale des meshes sélectionnés, retourne leur nombre
    meshes = checks.get_selected_meshes()
    if not meshes:
        raise ValueError("Sélectionne au moins un mesh dans la scène.")

    fixes.freeze_scale(meshes)
    return len(meshes)
