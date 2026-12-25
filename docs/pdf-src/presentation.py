"""mO2FLATTENER, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Transformer une instance Mod Organizer 2 en un dossier Skyrim prêt à jouer sur Mac.",
         "Turn a Mod Organizer 2 instance into a ready-to-play Skyrim folder on the Mac."))
d.toc()

d.opener("1", ("Pourquoi mO2FLATTENER", "Why mO2FLATTENER"),
         ("Le système de fichiers virtuel de Mod Organizer 2 ne fonctionne pas sur Mac. mO2FLATTENER écrit à la place un vrai dossier de jeu.",
          "Mod Organizer 2's virtual file system does not work on a Mac. mO2FLATTENER writes a real game folder instead."),
         "ch-instance.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait l'appli", "What the app does")) +
      cards([("Lit votre instance", "Profils, modlist.txt, Stock Game, overwrite et mods Root Builder.", "Reads your instance", "Profiles, modlist.txt, Stock Game, overwrite and Root Builder mods."),
             ("Résout les conflits", "Seul le fichier gagnant de chaque chemin est copié, dans l'ordre de priorité de MO2.", "Resolves conflicts", "Only the winning file of each path is copied, following MO2 priority."),
             ("Copie vite", "Copie sur plusieurs fils ; sur APFS, les fichiers sont clonés et ne prennent pas de place en plus.", "Copies fast", "Multi-threaded copy; on APFS files are cloned and use no extra space."),
             ("Prépare le Mac, si vous le voulez", "Un kit facultatif règle le jeu et la bouteille CrossOver, et tout peut être annulé depuis le bilan.", "Prepares for the Mac, if you wish", "An optional kit sets up the game and the CrossOver bottle, and everything can be undone from the report.")]),
      ("Présentation", "Overview"))

d.add(title(("Fenêtre", "Window"), ("Une seule fenêtre", "A single window")) +
      shot("fenetre", ("Instance, configurations et adaptation au Mac, de haut en bas.", "Instance, configuration and Mac adaptation, from top to bottom.")),
      ("Présentation", "Overview"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("On choisit l'instance et le dossier cible, puis on lance.", "Pick the instance and the target folder, then start."),
         "ch-copy.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Choisir l'instance.</b> Le profil et modlist.txt sont trouvés automatiquement.", "<b>Choose the instance.</b> The profile and modlist.txt are found automatically."),
             ("<b>Choisir le dossier cible</b> et, au besoin, où déposer plugins.txt et les INI.", "<b>Choose the target folder</b> and, if needed, where plugins.txt and the INI files go."),
             ("<b>Choisir l'usage :</b> dossier universel (rien de modifié) ou kit DXMT pour CrossOver.", "<b>Choose the use:</b> universal folder (nothing changed) or DXMT kit for CrossOver."),
             ("<b>Assembler.</b> Le journal détaille chaque étape, le bilan résume l'adaptation.", "<b>Assemble.</b> The log details each step, the report sums up the adaptation.")]) +
      shot("journal", ("Journal d'un assemblage de démonstration.", "Log of a demo assembly.")),
      ("Fonctionnement", "How it works"))

d.add(title(("Bilan Mac", "Mac report"), ("Chaque changement est dit", "Every change is listed")) +
      shot("bilan", ("Appliqué, échoué ou ignoré pour chaque correctif, avec annulation.", "Applied, failed or skipped for each fix, with undo.")),
      ("Fonctionnement", "How it works"))

d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites de l'appli.", "Technical facts and the limits of the app."),
         "ch-mac.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "2.0.3 · licence MIT"], ["Version", "2.0.3 · MIT license"]),
             (["Système", "macOS 15 ou plus récent · Apple Silicon"], ["System", "macOS 15 or later · Apple Silicon"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Appli", "Swift natif, signée et notarisée par Apple"], ["App", "Native Swift, signed and notarized by Apple"]),
             (["Mises à jour", "depuis l'appli, après contrôle de l'empreinte, de la signature et de la notarisation"], ["Updates", "from inside the app, after checking checksum, signature and notarization"])]) +
      h3(("Ce qu'elle ne fait pas", "What it does not do")) +
      bullets([("Elle ne télécharge aucun mod, pas même Bottled Shaders.", "It downloads no mod, not even Bottled Shaders."),
               ("L'assemblage lit l'instance MO2 sans la modifier.", "The assembly reads the MO2 instance without changing it."),
               ("Elle n'ajoute rien de propre au Mac au dossier universel.", "It adds nothing Mac-specific to the universal folder.")]) +
      identity("mO2FLATTENER fait partie du Skyrim Mac Toolkit.", "mO2FLATTENER is part of the Skyrim Mac Toolkit."),
      ("En bref", "At a glance"))
