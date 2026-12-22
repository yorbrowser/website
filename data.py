# Everything that changes from one release to the next.
SITE = "https://yorbrowser.com"
REPO = "https://github.com/yorbrowser/yor"
# Visits, counted without cookies by our own Umami. The number is public.
STATS, SITE_ID = "https://stats.yorbrowser.com", "5ddfe833-623f-437e-ad79-2bcd27aff007"
DISCORD = "https://discord.gg/dT5fgt6yVk"
VERSION, TAG, DATE = "0.1.0-alpha.4", "desktop-v0.1.0-alpha.4", "2026-12-22"
BUILT = "2026-12-22"
ALPHA = VERSION.rsplit(".", 1)[1]
BASE = f"{REPO}/releases/download/{TAG}/"
FILES = {  # key: (file, MB)
    "win": (f"Cra-Setup-{VERSION}.exe", 185), "deb": (f"cra-browser_{VERSION}_amd64.deb", 209),
    "rpm": (f"cra-browser-{VERSION}-1.x86_64.rpm", 235), "arch": ("cra-browser-0.1.0alpha.4-1-x86_64.pkg.tar.zst", 235),
    "app": (f"Cra-{VERSION}-x86_64.AppImage", 222), "tar": ("cra-linux-x64.tar.zst", 231),
}
# (feature, French), Arc, Yor: y yes, p partly, n no; the note in both languages.
TABLE = [
 (("Sidebar and tabs", "Barre latérale et onglets"), [
  (("Spaces, each with its own colours", "Espaces, chacun avec ses couleurs"), "y", "y", None),
  (("Pinned tabs, favorites, folders", "Onglets épinglés, favoris, dossiers"), "y", "y", None),
  (("Today tabs that archive themselves", "Onglets du jour qui s'archivent seuls"), "y", "y", None),
  (("Profiles", "Profils"), "y", "y", None),
  (("Live folders (GitHub, GitLab, Jira, RSS)", "Dossiers dynamiques (GitHub, GitLab, Jira, RSS)"), "y", "p", ("No pull request card, no plugins of your own", "Sans carte de pull request ni extensions maison")),
  (("Sidebar that hides and slides out", "Barre latérale qui se cache et glisse"), "y", "y", None),
  (("Previews on calendar and mail favorites", "Aperçus sur les favoris agenda et mail"), "y", "y", None),
  (("See-through window", "Fenêtre translucide"), "y", "n", None)]),
 (("Getting around", "Navigation"), [
  (("Command bar", "Barre de commande"), "y", "y", None),
  (("Split View", "Split View"), "y", "y", None),
  (("Peek", "Peek"), "y", "y", None),
  (("Air Traffic Control (links to the right space)", "Air Traffic Control (chaque lien dans son espace)"), "y", "y", None),
  (("Little window", "Petite fenêtre"), "y", "p", ("Its shortcut only works inside Yor", "Son raccourci ne marche que dans Yor")),
  (("Shortcuts you can change", "Raccourcis modifiables"), "y", "y", None)]),
 (("Pages", "Pages"), [
  (("Chrome extensions", "Extensions Chrome"), "y", "y", ("From the Chrome Web Store", "Depuis le Chrome Web Store")),
  (("Built-in ad and tracker blocker", "Bloqueur de pubs et de traqueurs intégré"), "n", "y", None),
  (("Boosts", "Boosts"), "y", "y", None),
  (("Picture in Picture", "Image dans l'image"), "y", "p", ("On Wayland, the desktop decides where it goes", "Sous Wayland, le bureau choisit sa place")),
  (("Private windows, saved passwords", "Fenêtres privées, mots de passe enregistrés"), "y", "y", None),
  (("Netflix and other protected video", "Netflix et autres vidéos protégées"), "y", "p", ("Netflix plays on Linux. Windows and Disney+ haven't been checked", "Netflix marche sous Linux. Windows et Disney+ restent à vérifier")),
  (("Page translation", "Traduction de page"), "y", "n", None),
  (("Reader, sites as apps, page change alerts", "Lecteur, sites en applis, alertes de changement"), "n", "y", None)]),
 (("Library and system", "Bibliothèque et système"), [
  (("Library: downloads, media, archive", "Bibliothèque : téléchargements, médias, archive"), "y", "y", None),
  (("Easels", "Easels"), "y", "y", None),
  (("Captures of a page", "Captures d'une page"), "y", "p", ("No editor yet", "Pas encore d'éditeur")),
  (("AI features", "Fonctions d'IA"), "y", "n", ("Not planned for now", "Pas prévu pour l'instant")),
  (("Sync between computers", "Synchronisation entre ordinateurs"), "y", "p", ("Through a folder you share, no account", "Par un dossier que vous partagez, sans compte")),
  (("Automatic updates", "Mises à jour automatiques"), "y", "p", ("Windows installer, AppImage and the unpacked folder. The other packages tell you", "Installateur Windows, AppImage et dossier décompressé. Les autres paquets préviennent")),
  (("Interface in French", "Interface en français"), "n", "y", None)]),
]
KEYS = [
 ("Ctrl T", "New tab, in the command bar", "Nouvel onglet, dans la barre de commande"), ("Ctrl L", "Edit the address", "Modifier l'adresse"),
 ("Ctrl W", "Close the tab", "Fermer l'onglet"), ("Ctrl Shift T", "Reopen a closed tab", "Rouvrir un onglet fermé"),
 ("Ctrl D", "Pin or unpin the tab", "Épingler ou détacher l'onglet"), ("Ctrl S", "Show or hide the sidebar", "Afficher ou cacher la barre latérale"),
 ("Alt 1 … 9", "Go to a space", "Aller à un espace"), ("Ctrl 1 … 9", "Go to a tab", "Aller à un onglet"),
 ("Ctrl Tab", "Switch to a recent tab", "Passer à un onglet récent"), ("Ctrl Alt Shift =", "Add a Split View", "Ajouter un Split View"),
 ("Ctrl Alt N", "Little window", "Petite fenêtre"), ("Ctrl Shift N", "Private window", "Fenêtre privée"), ("Ctrl Shift C", "Copy the address", "Copier l'adresse"),
]
