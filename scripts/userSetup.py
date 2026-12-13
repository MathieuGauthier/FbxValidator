# FbxValidator : ajoute un menu dans Maya au démarrage

from maya import cmds


def add_menu():
    # Crée le menu "FBX Validator" dans la barre de menus de Maya
    # Si le menu existe déjà, on le supprime pour ne pas avoir de doublon
    if cmds.menu("fbxValidatorMenu", exists=True):
        cmds.deleteUI("fbxValidatorMenu")

    cmds.menu("fbxValidatorMenu", label="FBX Validator", parent="MayaWindow")
    cmds.menuItem(label="Ouvrir l'outil", command=open_tool)


def open_tool(*args):
    # L'import est fait ici, au clic, pour ne rien charger au démarrage de Maya
    # *args : Maya envoie un argument au clic, qu'on n'utilise pas
    from fbx_validator import main
    main.show()


# Pas de menu en mode batch (Maya sans interface)
if not cmds.about(batch=True):
    # evalDeferred attend que l'interface de Maya soit prête avant de créer le menu
    cmds.evalDeferred(add_menu)