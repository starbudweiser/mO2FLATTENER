# mO2FLATTENER : guide d'utilisation

Version 2.0.3. [English version](USER_GUIDE_EN.md)

mO2FLATTENER assemble une instance Mod Organizer 2 en un vrai dossier de jeu Skyrim SE/AE. Le système de fichiers virtuel de MO2 ne fonctionne pas sur Mac ; l'appli copie donc dans le dossier cible les fichiers qui l'emportent.

## Ce qu'il faut

- Un Mac Apple Silicon sous macOS 15 Sequoia ou plus récent.
- Une instance Mod Organizer 2, avec ses sous-dossiers `mods` et `profiles`.
- Un dossier cible : une copie de Skyrim Special Edition, de préférence vide ou un Stock Game propre.
- Pour le kit DXMT seulement : une bouteille CrossOver.

## Installer

1. Téléchargez le zip depuis les releases GitHub ou Nexus Mods et décompressez-le.
2. Placez `mO2FLATTENER.app` dans le dossier Applications.

## La fenêtre

![La fenêtre principale](img/fenetre-fr.png)

| Réglage | Rôle |
| --- | --- |
| Dossier MO2 / MODS | La racine de l'instance. |
| Profil MO2 | Le premier profil trouvé est choisi. |
| Fichier modlist.txt | Rempli d'après le profil, modifiable avec « Parcourir ». |
| Racine du jeu cible | Le dossier où le jeu sera assemblé. |
| Liens physiques | Décoché par défaut. Ne sert qu'hors APFS, quand l'instance et la cible sont sur le même disque. |
| Arrêter en cas d'erreur de copie | Coché par défaut. |
| Copier plugins.txt | Coché par défaut : indiquez un dossier ou décochez. |
| Copier les INI | Coché par défaut : `skyrim.ini` et `skyrimprefs.ini` du profil. |

Les champs ne sont pas enregistrés d'une ouverture à l'autre ; seule la langue est conservée.

Choisissez la racine de l'instance et non son dossier `mods`. Avec le dossier `mods`, le profil est bien trouvé, mais les mods ne sont pas copiés.

## Assembler

1. Choisissez le dossier MO2 et vérifiez le profil.
2. Choisissez la racine du jeu cible.
3. Indiquez les dossiers de `plugins.txt` et des INI, ou décochez ces options.
4. Cliquez sur « Lancer l'assemblage complet » et suivez le journal. La progression s'affiche aussi sur l'icône du Dock.

![Le journal](img/journal-fr.png)

### Qui gagne en cas de conflit

Le dossier `STOCK GAME` (dans l'instance ou à côté) est pris en premier. Viennent ensuite les mods actifs dans l'ordre de priorité de MO2 (le plus bas de la liste l'emporte), puis `overwrite`, qui a toujours le dernier mot. Les noms sont comparés sans tenir compte de la casse.

### Ce qui arrive dans le dossier

- Le sous-dossier `Root` des mods Root Builder va à la racine du jeu, le reste dans `Data`.
- Sur APFS, chaque fichier est cloné : la copie est instantanée et ne prend pas de place en plus. Ailleurs, l'appli fait un lien physique si l'option est cochée, sinon une copie complète.
- Un fichier déjà présent au même endroit est remplacé ; les autres fichiers du dossier restent.
- Sont laissés de côté : `meta.ini`, `.pdb`, `.mohidden`, `.DS_Store`, les fichiers `._`, les dossiers comme `fomod`, `docs`, `readme`, `optional` ou `source`, et les `.txt`, `.md` et `.html` à la racine de `Data`.

## Adaptation au Mac

Vous choisissez avant l'assemblage :

- **Dossier universel (Stock)**, choisi par défaut : rien n'est ajouté ni modifié. Le dossier se copie vers Windows, CrossOver ou Wine.
- **Kit DXMT pour une bouteille CrossOver** : le jeu et la bouteille sont modifiés, et le dossier fonctionne avec cette bouteille. Sans bouteille, le kit n'est pas proposé.

![L'annonce des correctifs](img/adaptation-fr.png)

| Correctif | Effet |
| --- | --- |
| Moteur DXMT | Passe la bouteille sur DXMT (`cxbottle.conf`). |
| Pont mDLSS | Pose `d3d11.dll` à côté de `SkyrimSE.exe` pour DLSS. Le pont vient de mORTEX, qui doit être installé. |
| SSE Display Tweaks | Règle trois lignes de son fichier INI. |
| DLL en double | Écarte Terrain Helper, Inverse Square Lighting ou EVLaS quand Bottled Shaders est installé. |
| Compilateur de shaders | Remplace celui de Wine par celui de Microsoft (.NET 8 dans la bouteille). |
| DLL Wine | Déclare les DLL du jeu en `native,builtin`. |

L'appli ne télécharge ni n'embarque Bottled Shaders. Elle cherche l'archive (1.0.26 ou plus récente) dans les téléchargements de MO2 et de mABBAJACK, sinon elle renvoie à sa page Nexus.

### Vérifier et annuler

![Le bilan Mac](img/bilan-fr.png)

- Les fichiers d'origine sont gardés dans `_MAC_BACKUP`, à la racine du jeu. Ne supprimez pas ce dossier.
- Les boutons « Annuler » et « Tout annuler » sont dans le bilan, affiché jusqu'au prochain assemblage ou jusqu'à la fermeture de l'appli.
- Un nouvel assemblage sur le même dossier annule d'abord l'adaptation précédente.
- Avant de copier un dossier adapté ailleurs, faites « Tout annuler ».

## Si quelque chose bloque

| Situation | Que faire |
| --- | --- |
| Dossier MO2 ou `modlist.txt` introuvable | Vérifiez les chemins et le profil. |
| Destination de `plugins.txt` ou des INI manquante | Indiquez un dossier ou décochez l'option. |
| Erreur de copie | Le journal nomme le fichier. Corrigez la cause puis relancez. |
| Vous interrompez l'assemblage | Le dossier reste incomplet : relancez. Les correctifs du Mac ne s'interrompent pas. |
| Kit indisponible | Aucune bouteille CrossOver trouvée, ou outil `mackit` absent. |

## Langue, mises à jour, aide

Le menu Langue propose Automatique, Français, English, Español et Italiano. L'appli vérifie une fois par jour s'il existe une version plus récente, affiche ses notes et propose de l'installer. « Rechercher les mises à jour… » le fait à la demande.

Aide : [Discord du Skyrim Mac Toolkit](https://discord.gg/jRS4rvynx6). Bogues : [GitHub Issues](https://github.com/starbudweiser/mO2FLATTENER/issues). Licence MIT, sans garantie.
