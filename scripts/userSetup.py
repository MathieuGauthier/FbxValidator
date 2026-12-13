# FbxValidator : crée un shelf avec un bouton au démarrage de Maya

from maya import cmds
from maya import mel

SHELF_NAME = "FbxValidator"

# Code exécuté au clic sur le bouton
BUTTON_COMMAND = (
    "from fbx_validator import main\n"
    "main.show()"
)


# ---------------- Création du shelf ----------------

def add_shelf():
    # Le conteneur de tous les shelfs de Maya
    top_shelf = mel.eval("$tmp = $gShelfTopLevel")

    if cmds.shelfLayout(SHELF_NAME, exists=True):
        # Maya sauvegarde les shelfs : s'il existe déjà, on vide ses boutons
        # pour ne pas avoir de doublon
        old_buttons = cmds.shelfLayout(SHELF_NAME, query=True, childArray=True) or []
        for button in old_buttons:
            cmds.deleteUI(button)
    else:
        cmds.shelfLayout(SHELF_NAME, parent=top_shelf)

    cmds.shelfButton(
        parent=SHELF_NAME,
        label="FBX Validator",
        annotation="Ouvrir FBX Validator",
        image1="commandButton.png",
        imageOverlayLabel="FBX",
        sourceType="python",
        command=BUTTON_COMMAND,
    )


# Pas de shelf en mode batch (Maya sans interface)
if not cmds.about(batch=True):
    # evalDeferred attend que l'interface de Maya soit prête
    cmds.evalDeferred(add_shelf)