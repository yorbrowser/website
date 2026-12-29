# Everything that changes from one release to the next.
SITE = "https://yorbrowser.com"
REPO = "https://github.com/yorbrowser/yor"
# Visits, counted without cookies by our own Umami. The number is public.
STATS, SITE_ID = "https://stats.yorbrowser.com", "5ddfe833-623f-437e-ad79-2bcd27aff007"
DISCORD = "https://discord.gg/dT5fgt6yVk"
SOCIAL = [("YouTube", "https://www.youtube.com/@yorbrowser"), ("Instagram", "https://www.instagram.com/yor.browser/"), ("TikTok", "https://www.tiktok.com/@yor.browser")]
VERSION, TAG, DATE = "1.0.2", "desktop-v1.0.2", "2026-12-29"
BUILT = "2026-12-29"
ALPHA = VERSION.rsplit(".", 1)[1]
BASE = f"{REPO}/releases/download/{TAG}/"
FILES = {  # key: (file, MB)
    "win": (f"Yor-Setup-{VERSION}.exe", 190), "deb": (f"yor-browser_{VERSION}_amd64.deb", 218),
    "rpm": (f"yor-browser-{VERSION}-1.x86_64.rpm", 245), "arch": (f"yor-browser-{VERSION}-1-x86_64.pkg.tar.zst", 245),
    "app": (f"Yor-{VERSION}-x86_64.AppImage", 231), "tar": ("yor-linux-x64.tar.zst", 240),
}
# (feature, French), Arc, Yor: y yes, p partly, n no; the note in both languages.
TABLE = [
 (("Sidebar and tabs", "Barre latérale et onglets"), [
  (("Spaces, each with its own colours", "Espaces, chacun avec ses couleurs"), "y", "y", None),
  (("Pinned tabs, favorites, folders", "Onglets épinglés, favoris, dossiers"), "y", "y", None),
  (("Today tabs that archive themselves", "Onglets du jour qui s'archivent seuls"), "y", "y", None),
  (("Tidy Tabs", "Rangement des onglets en groupes"), "y", "y", ("By rules on your computer, with no AI", "Par des règles sur votre ordinateur, sans IA")),
  (("Profiles", "Profils"), "y", "y", None),
  (("Live folders (GitHub, GitLab, Jira, RSS)", "Dossiers dynamiques (GitHub, GitLab, Jira, RSS)"), "y", "y", None),
  (("Sidebar that hides and slides out", "Barre latérale qui se cache et glisse"), "y", "y", None),
  (("Previews on calendar and mail favorites", "Aperçus sur les favoris agenda et mail"), "y", "y", None),
  (("See-through window", "Fenêtre translucide"), "y", "p", ("Windows 11 and KDE", "Windows 11 et KDE"))]),
 (("Getting around", "Navigation"), [
  (("Command bar", "Barre de commande"), "y", "y", None),
  (("Split View", "Split View"), "y", "y", None),
  (("Peek", "Peek"), "y", "y", None),
  (("Air Traffic Control (links to the right space)", "Air Traffic Control (chaque lien dans son espace)"), "y", "y", None),
  (("Little window", "Petite fenêtre"), "y", "y", None),
  (("Shortcuts you can change", "Raccourcis modifiables"), "y", "y", None)]),
 (("Pages", "Pages"), [
  (("Chrome extensions", "Extensions Chrome"), "y", "y", ("From the Chrome Web Store", "Depuis le Chrome Web Store")),
  (("Built-in ad and tracker blocker", "Bloqueur de pubs et de traqueurs intégré"), "n", "y", None),
  (("Boosts", "Boosts"), "y", "y", None),
  (("Picture in Picture", "Image dans l'image"), "y", "p", ("On Wayland, the desktop decides where it goes", "Sous Wayland, le bureau choisit sa place")),
  (("Private windows, saved passwords", "Fenêtres privées, mots de passe enregistrés"), "y", "y", None),
  (("Netflix and other protected video", "Netflix et autres vidéos protégées"), "y", "p", ("Netflix plays on Linux. Windows and Disney+ haven't been checked", "Netflix marche sous Linux. Windows et Disney+ restent à vérifier")),
  (("Page translation", "Traduction de page"), "y", "y", ("On your computer, nothing is sent", "Sur votre ordinateur, rien n'est envoyé")),
  (("Reader, sites as apps, page change alerts", "Lecteur, sites en applis, alertes de changement"), "n", "y", None)]),
 (("Library and system", "Bibliothèque et système"), [
  (("Library: downloads, media, archive", "Bibliothèque : téléchargements, médias, archive"), "y", "y", None),
  (("Easels", "Easels"), "y", "y", None),
  (("Captures of a page", "Captures d'une page"), "y", "y", None),
  (("AI features", "Fonctions d'IA"), "y", "n", ("After 1.0, with your own key", "Après la 1.0, avec votre propre clé")),
  (("Sync between computers", "Synchronisation entre ordinateurs"), "y", "p", ("Through a folder you share, no account", "Par un dossier que vous partagez, sans compte")),
  (("Automatic updates", "Mises à jour automatiques"), "y", "p", ("Windows installer, AppImage and the unpacked folder. The other packages ask for a click and your password", "Installateur Windows, AppImage et dossier décompressé. Les autres paquets demandent un clic et votre mot de passe")),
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
