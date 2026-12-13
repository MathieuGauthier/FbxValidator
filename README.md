# FbxValidator

Module Maya qui vérifie qu'un FBX respecte les règles d'un pipeline et corrige
ce qui peut l'être. Il ajoute un shelf **FbxValidator** avec un bouton qui ouvre
l'outil (PySide6). Projet final du cours NAND403.


# Installation

Avant l'ouverture de MAYA

1. Sur cette page GitHub, clique sur **Code → Download ZIP**, puis décompresse le fichier.

2. Le dossier ZIP de Git ajoute -main à la fin, supprimez -main pour que le nom du dossier soit : FbxValidator

3. Dans le dossier décompressé, sortir le `FbxValidator.mod` pour le placer côte à côte de `FbxValidator`
   dans le dossier `modules` de Maya : `C:\Users\<nom>\Documents\maya\modules`

   > Note : si le dossier `modules` n'existe pas, crée-le.

4. Redémarre Maya complètement (un module n'est lu qu'au démarrage).

5. Un onglet **FbxValidator** apparaît dans le shelf.



# Utilisation

1. Clique sur le bouton **FBX Validator** de l'onglet **FbxValidator**.

2. Choisis un FBX avec **Parcourir** puis **Importer**, ou clique sur
   **Passer l'import** pour utiliser un objet déjà dans Maya.

3. Sélectionne un ou plusieurs objets, coche les vérifications voulues et
   clique sur **Valider la sélection** (ou coche **Validation en direct**).

   > Note : cocher **Validation en direct** signifie que chaque changement sera automatique vérifié et validé en temps réel.
   > ✅ veut dire conforme, ❌ veut dire non conforme.
   >
   >**Important** : cet outil oblige un prefix et un suffix.
   
4. Corrige avec **Appliquer le nommage** ou **Geler le scale**.
   Un seul **CTRL+Z** annule chaque correction.