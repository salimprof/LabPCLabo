# SamPro Playlist Extractor

Outil de préparation de sources YouTube pour NotebookLM, les enseignants et les étudiants. Il extrait les métadonnées des playlists publiques, sans télécharger de vidéo ni d'audio.

## Installation

Installer Python 3, puis :

```bash
python -m pip install -U yt-dlp
```

Télécharger le fichier `scripts/extract_playlist.py` et l'exécuter.

## Exemples

```bash
python scripts/extract_playlist.py "https://www.youtube.com/playlist?list=PLnjaGA_b3hAHn3sCQ3r_ivWYUullQQiGi" --format txt -o liens.txt
python scripts/extract_playlist.py "URL_DE_LA_PLAYLIST" --format csv -o videos.csv
python scripts/extract_playlist.py "URL_DE_LA_PLAYLIST" --format json -o videos.json
python scripts/extract_playlist.py "URL_DE_LA_PLAYLIST" --format md -o videos.md
```

Le fichier TXT contient un lien par ligne, prêt à copier vers NotebookLM. Les autres formats conservent titres, positions et, pour CSV et JSON, durées disponibles. Les doublons restent dans l'ordre d'origine. Les entrées indisponibles ne produisent aucun faux lien.

L'utilitaire indique sur la sortie d'erreur le nombre observé, les entrées indisponibles et le nombre annoncé lorsqu'il est disponible. Codes de sortie : 0, nombre cohérent sans entrée indisponible ; 1, erreur d'extraction ; 2, résultat partiel ou complétude inconnue. L'accès à YouTube dépend du réseau et de la disponibilité des métadonnées. NotebookLM peut refuser certaines vidéos selon les transcriptions disponibles.

## Skill ChatGPT / Codex

Le fichier `SKILL.md`, le dossier `agents/` et le script constituent la définition réutilisable du skill. Importer le dossier dans une interface prenant en charge les skills. Il privilégie les liens vérifiés et prévoit une extraction navigateur lorsque la recherche ne suffit pas.

## Validation

Tests locaux effectués sur un jeu de données simulé : validation des URL, conservation des doublons, vidéos indisponibles et quatre formats exportables. L'exécution de yt-dlp sur une playlist réelle dépend de l'installation locale et de l'accès à YouTube.
