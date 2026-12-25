"""mO2FLATTENER, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User guide"), "cover-guide.jpg")
d.cover(("Assembler une instance Mod Organizer 2 en un vrai dossier de jeu, adapter ce dossier au Mac et savoir quoi faire en cas d'erreur.",
         "Build a real game folder from a Mod Organizer 2 instance, adapt it to the Mac and know what to do when something fails."))
d.toc()

# 1
d.opener("1", ("Préparer", "Get ready"),
         ("Ce qu'il faut avoir avant de lancer un assemblage.", "What you need before starting an assembly."),
         "ch-instance.jpg", ("Préparer", "Get ready"))

d.add(title(("Préparer", "Get ready"), ("Avant de commencer", "Before you start")) +
      table((["Élément", "Détail"], ["Item", "Details"]),
            [(["Mac", "Apple Silicon (M1 ou plus récent), macOS 15 Sequoia ou plus récent"], ["Mac", "Apple Silicon (M1 or later), macOS 15 Sequoia or later"]),
             (["Instance MO2", "Son dossier racine, avec les sous-dossiers mods et profiles"], ["MO2 instance", "Its root folder, with the mods and profiles subfolders"]),
             (["Dossier cible", "Une copie de Skyrim Special Edition, de préférence vide ou un Stock Game propre"], ["Target folder", "A copy of Skyrim Special Edition, ideally empty or a clean Stock Game"]),
             (["CrossOver", "Seulement pour le kit DXMT : une bouteille CrossOver"], ["CrossOver", "Only for the DXMT kit: one CrossOver bottle"])]) +
      h3(("Installer", "Install")) +
      steps([("Téléchargez le zip depuis les releases GitHub ou Nexus Mods et décompressez-le.", "Download the zip from the GitHub releases or Nexus Mods and unzip it."),
             ("Placez <b>mO2FLATTENER.app</b> dans le dossier Applications, puis ouvrez-la.", "Move <b>mO2FLATTENER.app</b> to the Applications folder, then open it.")]) +
      note(("Choisissez la racine de l'instance et non son dossier mods. Avec le dossier mods, le profil est bien trouvé, mais les mods ne sont pas copiés.",
            "Choose the instance root, not its mods folder. With the mods folder the profile is still found, but the mods are not copied.")),
      ("Préparer", "Get ready"))

d.add(title(("La fenêtre", "The window"), ("Les champs à remplir", "The fields to fill in")) +
      shot("fenetre", ("La fenêtre avec une instance de démonstration.", "The window with a demo instance.")),
      ("Préparer", "Get ready"))

d.add(title(("Champs", "Fields"), ("Ce que fait chaque réglage", "What each setting does")) +
      table((["Réglage", "Rôle"], ["Setting", "Purpose"]),
            [(["Dossier MO2 / MODS", "La racine de l'instance. Les profils sont lus dans profiles."], ["MO2 / MODS Folder", "The instance root. Profiles are read from profiles."]),
             (["Profil MO2", "Le premier profil trouvé est choisi ; changez-le dans la liste."], ["MO2 Profile", "The first profile found is selected; change it in the list."]),
             (["Fichier modlist.txt", "Rempli d'après le profil ; « Parcourir » en choisit un autre."], ["modlist.txt File", "Filled from the profile; “Browse” picks another one."]),
             (["Racine du jeu cible", "Le dossier où le jeu sera assemblé."], ["Target Game Root", "The folder where the game will be assembled."]),
             (["Liens physiques", "Décoché par défaut. Ne sert qu'hors APFS, sur un même disque."], ["Hardlinks", "Off by default. Only useful outside APFS, on the same disk."]),
             (["Arrêter en cas d'erreur", "Coché par défaut."], ["Stop on copy error", "On by default."]),
             (["Copier plugins.txt", "Coché par défaut : indiquez le dossier de destination, ou décochez."], ["Copy plugins.txt", "On by default: set a destination folder, or untick it."]),
             (["Copier les INI", "Coché par défaut : skyrim.ini et skyrimprefs.ini du profil."], ["Copy INIs", "On by default: the profile's skyrim.ini and skyrimprefs.ini."])]) +
      note(("Les champs ne sont pas enregistrés d'une ouverture à l'autre. Seule la langue est conservée.",
            "The fields are not saved between launches. Only the language is kept.")),
      ("Préparer", "Get ready"))

# 2
d.opener("2", ("Assembler", "Assemble"),
         ("Lancer l'assemblage, suivre le journal et comprendre quel fichier l'emporte.", "Start the assembly, follow the log and understand which file wins."),
         "ch-copy.jpg", ("Assembler", "Assemble"), right=True)

d.add(title(("Assemblage", "Assembly"), ("En quatre étapes", "In four steps")) +
      steps([("Choisissez le <b>dossier MO2</b> et vérifiez le profil.", "Choose the <b>MO2 folder</b> and check the profile."),
             ("Choisissez la <b>racine du jeu cible</b>.", "Choose the <b>target game root</b>."),
             ("Indiquez les dossiers de plugins.txt et des INI, ou décochez ces options.", "Set the folders for plugins.txt and the INI files, or untick those options."),
             ("Cliquez sur <b>Lancer l'assemblage complet</b> et suivez le journal et la barre de progression, reprise sur l'icône du Dock.",
              "Click <b>Start complete assembly</b> and follow the log and the progress bar, mirrored on the Dock icon.")]) +
      h3(("Qui gagne en cas de conflit", "Who wins a conflict")) +
      text("Le Stock Game est pris en premier s'il existe un dossier STOCK GAME dans l'instance ou à côté. Viennent ensuite les mods actifs, dans l'ordre de priorité de MO2 (le plus bas de la liste l'emporte), puis overwrite, qui a toujours le dernier mot. Les noms sont comparés sans tenir compte de la casse.",
           "The Stock Game is taken first when a STOCK GAME folder sits inside the instance or next to it. Active mods come next, in MO2 priority order (the lowest one in the list wins), then overwrite, which always has the last word. Names are compared ignoring case."),
      ("Assembler", "Assemble"))

d.add(title(("Copie", "Copy"), ("Ce qui arrive dans le dossier", "What ends up in the folder")) +
      bullets([("Les mods « Root Builder » (sous-dossier Root) vont à la racine du jeu, le reste dans Data.", "“Root Builder” mods (Root subfolder) go to the game root, everything else to Data."),
               ("Sur APFS, chaque fichier est cloné : une copie instantanée qui ne prend pas de place en plus. Ailleurs, lien physique si l'option est cochée, sinon copie complète.",
                "On APFS each file is cloned: an instant copy that uses no extra space. Elsewhere, a hard link if the option is ticked, otherwise a full copy."),
               ("Un fichier déjà présent au même endroit est remplacé. Les autres fichiers du dossier restent.", "A file already at the same place is replaced. Other files in the folder stay."),
               ("Sont laissés de côté : meta.ini, .pdb, .mohidden, .DS_Store, les fichiers « ._ », les dossiers comme fomod, docs, readme, optional ou source, et les .txt, .md et .html à la racine de Data.",
                "Left out: meta.ini, .pdb, .mohidden, .DS_Store, “._” files, folders such as fomod, docs, readme, optional or source, and .txt, .md and .html files at the root of Data.")]) +
      shot("journal", ("Le journal à la fin d'un assemblage de démonstration.", "The log at the end of a demo assembly.")),
      ("Assembler", "Assemble"))

# 3
d.opener("3", ("Adaptation au Mac", "Mac adaptation"),
         ("Laisser le dossier universel, ou le préparer pour une bouteille CrossOver.", "Keep the folder universal, or prepare it for a CrossOver bottle."),
         "ch-mac.jpg", ("Mac", "Mac"))

d.add(title(("Choix", "Choice"), ("Deux façons d'utiliser le jeu", "Two ways to use the game")) +
      table((["", "Dossier universel (Stock)", "Kit DXMT pour CrossOver"], ["", "Universal folder (Stock)", "DXMT kit for CrossOver"]),
            [(["Choix par défaut", "Oui", "Non"], ["Default", "Yes", "No"]),
             (["Dossier", "Rien n'est ajouté ni modifié", "Pont DLSS, réglages d'affichage, DLL en double écartées"], ["Folder", "Nothing added or changed", "DLSS bridge, display settings, duplicate DLLs set aside"]),
             (["Bouteille", "Inchangée", "Modifiée"], ["Bottle", "Unchanged", "Changed"]),
             (["Ensuite", "Windows, CrossOver, Wine…", "Fonctionne avec la bouteille choisie"], ["Afterwards", "Windows, CrossOver, Wine…", "Works with the chosen bottle"])]) +
      text("Sans bouteille CrossOver, le kit n'est pas proposé. La bouteille qui contient le jeu est détectée, sinon la première trouvée est choisie ; vous pouvez la changer.",
           "Without a CrossOver bottle the kit is not offered. The bottle that holds the game is detected, otherwise the first one found is selected; you can change it."),
      ("Mac", "Mac"))

d.add(title(("Annonce", "Preview"), ("Voir avant d'agir", "See it before it happens")) +
      shot("adaptation", ("Avant un premier assemblage, seuls les correctifs de la bouteille sont annoncés.", "Before a first assembly, only the bottle fixes are announced.")),
      ("Mac", "Mac"))

d.add(title(("Correctifs", "Fixes"), ("Ce que le kit peut appliquer", "What the kit can apply")) +
      table((["Correctif", "Effet"], ["Fix", "Effect"]),
            [(["Moteur DXMT", "Passe la bouteille sur DXMT (cxbottle.conf)."], ["DXMT engine", "Switches the bottle to DXMT (cxbottle.conf)."]),
             (["Pont mDLSS", "Pose d3d11.dll à côté de SkyrimSE.exe pour DLSS. Le pont vient de mORTEX : il doit être installé."], ["mDLSS bridge", "Puts d3d11.dll next to SkyrimSE.exe for DLSS. The bridge comes from mORTEX, which must be installed."]),
             (["SSE Display Tweaks", "Règle trois lignes de son fichier INI."], ["SSE Display Tweaks", "Sets three lines of its INI file."]),
             (["DLL en double", "Écarte Terrain Helper, Inverse Square Lighting ou EVLaS quand Bottled Shaders est installé."], ["Duplicate DLLs", "Sets aside Terrain Helper, Inverse Square Lighting or EVLaS when Bottled Shaders is installed."]),
             (["Compilateur de shaders", "Remplace celui de Wine par celui de Microsoft (.NET 8 dans la bouteille)."], ["Shader compiler", "Replaces Wine's with Microsoft's (.NET 8 in the bottle)."]),
             (["DLL Wine", "Déclare les DLL du jeu en « native,builtin »."], ["Wine DLLs", "Sets the game's DLLs to “native,builtin”."])]) +
      note(("<b>Bottled Shaders</b> n'est ni téléchargé ni embarqué. L'appli cherche l'archive (1.0.26 ou plus récente) dans les téléchargements de MO2 et de mABBAJACK, sinon elle renvoie à sa page Nexus.",
            "<b>Bottled Shaders</b> is neither downloaded nor bundled. The app looks for the archive (1.0.26 or later) in the MO2 and mABBAJACK downloads, and otherwise links to its Nexus page.")),
      ("Mac", "Mac"))

d.add(title(("Bilan", "Report"), ("Vérifier et annuler", "Check and undo")) +
      shot("bilan", ("Le Bilan Mac, avec un bouton par correctif et « Tout annuler ».", "The Mac report, with one button per fix and “Undo all”.")),
      ("Mac", "Mac"))

d.add(title(("Sauvegarde", "Backup"), ("Revenir en arrière", "Going back")) +
      bullets([("Les fichiers d'origine sont gardés dans le dossier <b>_MAC_BACKUP</b>, à la racine du jeu. Ne le supprimez pas.", "Original files are kept in the <b>_MAC_BACKUP</b> folder at the game root. Do not delete it."),
               ("Les boutons « Annuler » se trouvent dans le bilan, affiché jusqu'au prochain assemblage ou jusqu'à la fermeture de l'appli.", "The “Undo” buttons are in the report, which stays until the next assembly or until you quit the app."),
               ("Un nouvel assemblage sur le même dossier annule d'abord l'adaptation précédente.", "A new assembly on the same folder first undoes the previous adaptation."),
               ("Avant de copier un dossier adapté vers Windows ou une autre bouteille, faites « Tout annuler ».", "Before copying an adapted folder to Windows or another bottle, use “Undo all”.")]),
      ("Mac", "Mac"))

# 4
d.chapter("4", ("Problèmes, mises à jour et aide", "Troubleshooting, updates and help"))
d.add(title(("Dépannage", "Troubleshooting"), ("Si quelque chose bloque", "If something gets stuck")) +
      table((["Message ou situation", "Que faire"], ["Message or situation", "What to do"]),
            [(["Dossier MO2 ou modlist.txt introuvable", "Vérifiez les deux chemins et le profil."], ["MO2 folder or modlist.txt not found", "Check both paths and the profile."]),
             (["Destination de plugins.txt ou des INI manquante", "Indiquez un dossier ou décochez l'option."], ["Missing plugins.txt or INI destination", "Set a folder or untick the option."]),
             (["Erreur de copie", "Le journal nomme le fichier. Corrigez la cause puis relancez."], ["Copy error", "The log names the file. Fix the cause and start again."]),
             (["Interrompre", "Arrête la copie ; le dossier reste incomplet, relancez l'assemblage. Les correctifs du Mac, eux, ne s'interrompent pas."], ["Abort", "Stops the copy; the folder is left incomplete, so run the assembly again. Mac fixes cannot be interrupted."]),
             (["Kit indisponible", "Aucune bouteille CrossOver trouvée, ou outil mackit absent."], ["Kit unavailable", "No CrossOver bottle found, or the mackit tool is missing."])]) +
      h3(("Langue et mises à jour", "Language and updates")) +
      text("Le menu Langue propose Automatique, Français, English, Español et Italiano. L'appli vérifie une fois par jour s'il existe une version plus récente, affiche ses notes et propose de l'installer. Le menu « Rechercher les mises à jour… » le fait à la demande.",
           "The Language menu offers Automatic, Français, English, Español and Italiano. Once a day the app checks for a newer version, shows its notes and offers to install it. “Check for updates…” in the menu does it on demand."),
      ("Aide", "Help"))

d.add(title(("Aide", "Help"), ("Licence et contact", "License and contact")) +
      identity("mO2FLATTENER fait partie du Skyrim Mac Toolkit.", "mO2FLATTENER is part of the Skyrim Mac Toolkit.") +
      text(["Publié sous <b>licence MIT</b>, en l'état et sans garantie.", "Aide : Discord du Skyrim Mac Toolkit, <b>discord.gg/jRS4rvynx6</b>.", "Signaler un bogue : <b>github.com/starbudweiser/mO2FLATTENER/issues</b>."],
           ["Released under the <b>MIT license</b>, as is and without warranty.", "Help: the Skyrim Mac Toolkit Discord, <b>discord.gg/jRS4rvynx6</b>.", "Report a bug: <b>github.com/starbudweiser/mO2FLATTENER/issues</b>."], tags=True),
      ("Aide", "Help"))
