# TVSnex — Manuel d'utilisation

TVSnex montre en temps réel vers quels serveurs se connecte une TV Android pendant que vous l'utilisez : quelle app, quel domaine, quelle IP, dans quel pays, avec combien de trafic. La TV se connecte au PC avec adb, en Wi-Fi ou en USB. Sur la TV tourne une petite app (l'*agent*) qui crée un VPN local et ne lit que les métadonnées des connexions : le contenu du trafic n'est jamais déchiffré (pas de MITM). Pendant la surveillance, seule une petite icône VPN en bas à gauche reste visible sur la TV ; tout le reste se regarde sur le PC.

Les numéros orange sur les images correspondent aux listes numérotées du texte.

## Sommaire

1. [Avant de commencer](#1-avant-de-commencer)
2. [Activer le débogage sur la TV](#2-activer-le-débogage-sur-la-tv)
3. [Premier lancement : langue et conditions d'utilisation](#3-premier-lancement--langue-et-conditions-dutilisation)
4. [Connecter la TV](#4-connecter-la-tv)
5. [Les autres réglages](#5-les-autres-réglages)
6. [La fenêtre principale](#6-la-fenêtre-principale)
7. [Démarrer et arrêter la surveillance](#7-démarrer-et-arrêter-la-surveillance)
8. [Non fiables et Fiables](#8-non-fiables-et-fiables)
9. [L'échelle de dangerosité](#9-léchelle-de-dangerosité)
10. [Détails et Détail IP](#10-détails-et-détail-ip)
11. [Carte](#11-carte)
12. [Graphe](#12-graphe)
13. [Chronologie](#13-chronologie)
14. [DNS](#14-dns)
15. [Alertes](#15-alertes)
16. [Écran de la TV](#16-écran-de-la-tv)
17. [Sessions, relecture, signets et export](#17-sessions-relecture-signets-et-export)
18. [Les journaux enregistrés sur la TV](#18-les-journaux-enregistrés-sur-la-tv)
19. [Infos et licences](#19-infos-et-licences)
20. [Problèmes fréquents](#20-problèmes-fréquents)

---

## 1. Avant de commencer

Il vous faut :

- un PC Windows avec TVSnex, sur le même réseau domestique que la TV (Wi-Fi ou câble) ;
- une TV Android (Android TV, Google TV ou un boîtier Android, Android 5.0 ou plus récent) ;
- le **débogage** activé sur la TV (voir le [chapitre 2](#2-activer-le-débogage-sur-la-tv)).

TVSnex n'installe rien dans le système. Il utilise adb depuis son propre dossier `tools` (téléchargeable dans l'onglet Réglages) ou celui de l'Android SDK, s'il est déjà sur le PC.

## 2. Activer le débogage sur la TV

Le débogage s'active une seule fois, avec la télécommande. Les noms des menus varient un peu selon la marque ; voici les chemins les plus courants.

**Débloquer les options pour les développeurs**

1. Ouvrez les **Paramètres** (la roue dentée en haut à droite de l'écran d'accueil, ou la touche paramètres de la télécommande).
2. Allez dans **Préférences de l'appareil › À propos** (sur Google TV : **Système › À propos**).
3. Descendez jusqu'à **Build** (ou *Build de l'OS Android TV*) et appuyez sept fois de suite sur **OK**. Le message *Vous êtes maintenant développeur* apparaît.
4. Revenez en arrière : **Préférences de l'appareil** (ou **Système**) contient maintenant **Options pour les développeurs**.

**Activer le débogage**

Dans **Options pour les développeurs**, activez :

- **Débogage USB** — toujours nécessaire, sur beaucoup de TV aussi pour la connexion Wi-Fi ;
- **Débogage réseau** (ou **Débogage ADB via le réseau**) — pour se connecter en Wi-Fi sur le port 5555 ;
- sinon, sur les TV sous Android 11 ou plus récent, **Débogage sans fil** : la TV affiche une adresse IP avec un port et, avec *Associer l'appareil avec un code d'association*, un second port et un code à 6 chiffres.

**Trouver l'IP de la TV**

**Paramètres › Réseau et Internet** (ou **Réseau**) : choisissez le réseau de la TV ; l'adresse IP figure dans la page de détails (par exemple `192.168.1.50`). Sur beaucoup de TV elle est aussi dans **Préférences de l'appareil › À propos › État**.

**Fire TV (Amazon)** : **Paramètres › Ma Fire TV › À propos**, appuyez sept fois sur le nom de l'appareil ; puis activez **Options pour les développeurs › Débogage ADB**.

À la première connexion la TV demande **« Autoriser le débogage ? »** (ou *Autoriser le débogage USB ?*) : cochez **Toujours autoriser depuis cet ordinateur** et confirmez avec la télécommande. Sans confirmation, TVSnex voit la TV comme *non autorisée*.

Quand vous n'utilisez plus TVSnex, vous pouvez désactiver le débogage dans le même menu : l'agent sur la TV s'arrête alors de lui-même.

## 3. Premier lancement : langue et conditions d'utilisation

Au premier lancement apparaît une fenêtre qu'on ne peut ni fermer ni mettre derrière les autres.

![Choix de la langue](01-language.png)

1. **Choisissez la langue** : Italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά ou Shqip. Elle vaut pour tout le programme et pour l'app sur la TV (transmise à chaque Start) ; elle se change ensuite dans l'onglet Réglages.

![Conditions d'utilisation](02-terms.png)

1. **Lisez les conditions d'utilisation**, dans la langue choisie.
2. **J'accepte** ne s'active qu'après avoir fait défiler le texte jusqu'au bout. **Je refuse** ferme le programme.

L'acceptation est enregistrée : la fenêtre ne revient que si la version des conditions change.

## 4. Connecter la TV

La connexion se fait dans l'onglet **Réglages**, cadre **TV en Wi-Fi · adb**.

![Connecter la TV en Wi-Fi](13-config-wifi.png)

1. **IP DE LA TV** : l'adresse trouvée au [chapitre 2](#2-activer-le-débogage-sur-la-tv).
2. **PORT** : 5555 pour le *Débogage réseau* ; avec le *Débogage sans fil*, le port affiché par la TV.
3. **Connecter** connecte la TV. La première fois, confirmez *« Autoriser le débogage ? »* sur la TV. La TV apparaît dans le menu **APPAREIL** de l'en-tête.
4. **Déconnecter** ferme la connexion (surveillance arrêtée).
5. **De l'USB au Wi-Fi** : si la TV est reliée par un câble USB, il lit son IP, active le débogage réseau sur le port 5555 et se connecte en Wi-Fi ; vous pouvez ensuite débrancher le câble.
6. **Associer** (débogage sans fil d'Android 11+) : saisissez le **port** et le **code** que la TV affiche dans *Associer l'appareil avec un code d'association*, appuyez sur Associer puis sur **Connecter** avec le port du débogage sans fil (pas celui d'association).
7. **Connecter au démarrage du programme** : reconnecte la TV à chaque ouverture de TVSnex.

La connexion fonctionne aussi par câble USB, si la TV a un port USB adapté au débogage : branchez-la et appuyez sur **F5** (ou ↻ à côté du menu APPAREIL).

## 5. Les autres réglages

Chaque téléchargement ne se fait que quand vous appuyez sur son bouton et peut être arrêté avec **Interrompre**. Ensuite tout fonctionne sans réseau.

- **ADB · Android Platform Tools** — **Télécharger / mettre à jour depuis Google** place adb dans le dossier `tools` du programme. S'il manque, TVSnex utilise celui de l'Android SDK.
- **Écran de la TV · scrcpy** — **Télécharger / mettre à jour depuis GitHub** télécharge scrcpy, pour le bouton [Écran de la TV](#16-écran-de-la-tv).

![Position, base de données et carte](14-config-position.png)

1. **⌖ Depuis Windows (Wi-Fi/GPS)** : la position la plus précise. Elle utilise le service de localisation de Windows de ce PC, qui est dans le même logement que la TV (en général à moins de 100 m). Dans *Paramètres Windows › Confidentialité et sécurité › Localisation*, les services de localisation et l'accès pour les applications de bureau doivent être activés. Au premier lancement TVSnex la demande tout seul ; le bouton **⌖** de la carte fait la même chose.
2. **LATITUDE, LONGITUDE et NOM** : saisissez-les et appuyez sur **Enregistrer la position**, ou clic droit sur la carte › **Définir ma position ici**. **Détecter depuis mon IP publique** n'est qu'indicatif : l'erreur peut atteindre des dizaines de kilomètres.
3. **Base des villes des IP** : **Télécharger / mettre à jour** (DB-IP City Lite, ~60 Mo) ou **Choisir un fichier .mmdb…**. Elle sert à placer les destinations sur la carte.
4. **Télécharger la carte** : la carte au niveau des villes (Natural Earth 1:10m), téléchargée une fois dans `pc/data` et dessinée par le programme, sans tuiles d'internet. Sans elle, c'est la carte de base incluse qui s'affiche.
5. **Carte sombre** change les couleurs de la carte.

Plus bas : **Organisations des IP** (DB-IP ASN Lite, pour le Graphe et la colonne Org / ASN), **Listes de réputation** (traceurs, malwares, Tor), **Détail IP · plages cloud** et les **clés API** facultatives (VirusTotal, AbuseIPDB, Shodan, ipinfo.io), enregistrées uniquement sur le PC.

![Agent, langue et mises à jour](15-config-agent.png)

1. **APK** : l'app à installer sur la TV. Vide = celle par défaut (`TVSnex.apk` dans le dossier du projet) ; **Parcourir…** pour en choisir une autre, puis **Enregistrer**.
2. **Installer maintenant** : installe l'app sur la TV tout de suite et accorde les autorisations par adb (VPN pré-autorisé, superposition pour l'icône, notifications). D'habitude inutile : Start le fait.
3. **Désinstaller de la TV** : retire l'app de la TV, après confirmation. TVSnex ne la désinstalle jamais tout seul.
4. **Langue** : la langue du programme et de l'app sur la TV.

**Mises à jour › Rechercher des mises à jour** vérifie, seulement quand vous appuyez, s'il existe une nouvelle version ; rien n'est téléchargé ni installé.

## 6. La fenêtre principale

![Fenêtre principale](03-main.png)

1. **APPAREIL** : la TV connectée (↻ ou **F5** actualisent la liste). À droite, l'état de la surveillance et le type de connexion (Wi-Fi ou USB).
2. **▶ Start monitor** démarre la surveillance ; ensuite le bouton devient **■ Stop monitor**. Surveillance arrêtée, **🗑 Tout effacer** apparaît en dessous ; en cours, **🔖 Signet**.
3. **📺 Écran de la TV** affiche l'écran de la TV sur le PC (voir [chapitre 16](#16-écran-de-la-tv)).
4. **Données :** **Exporter CSV · JSON · pcapng**, **Rapport HTML**, **Ouvrir le dossier d'export**.
5. **📖 Manuel** ouvre ce manuel. La zone de recherche (**Ctrl+F**) surligne les occurrences : **Entrée** ou **F3** la suivante, **Maj+Entrée** la précédente.
6. **Options :** **Masquer les requêtes DNS**, **DNS inverse des IP**, **Mettre la vue en pause** (fige les listes ; les données continuent d'arriver).
7. **État :** les voyants ADB, DEVICE, AGENT, VPN et STREAM, verts quand cette partie fonctionne.
8. **Compteurs :** Connexions, Destinations, Non fiables, Fiables, Trafic par seconde.
9. **Onglets :** Réglages, Non fiables, Fiables, Carte, Graphe, Chronologie, DNS, Alertes, Sessions.
10. **Filtrer domaine, IP ou app** (**Ctrl+F**) et le menu **TRIER**.
11. **Détails** de la ligne sélectionnée, avec le bouton **Détail IP**.
12. **Journal** avec les messages du programme.

## 7. Démarrer et arrêter la surveillance

1. Connectez la TV ([chapitre 4](#4-connecter-la-tv)) : le menu APPAREIL affiche son modèle.
2. Appuyez sur **▶ Start monitor**. TVSnex installe l'app sur la TV si elle manque ou si la version diffère, lui accorde les autorisations et la lance.
3. La TV affiche pendant 5 secondes l'**avertissement** que la surveillance réseau va commencer, avec un bouton **Annuler**. Puis le VPN local démarre, l'app se réduit d'elle-même et seule la petite **icône VPN en bas à gauche** (plus la notification) reste sur la TV.
4. Quand les voyants d'État sont verts, les connexions arrivent dans les listes. Utilisez la TV comme d'habitude : changez de chaîne, ouvrez des apps.
5. Appuyez sur **■ Stop monitor** pour finir : la surveillance s'arrête, l'icône disparaît et l'app sur la TV se ferme. **L'app reste installée.** La session est enregistrée dans l'onglet Sessions.

La surveillance s'arrête aussi d'elle-même, et l'app se ferme, si :

- la liaison avec le PC est coupée plus de 30 secondes (Wi-Fi coupé, PC éteint, programme fermé brutalement) ;
- le débogage est désactivé sur la TV ;
- le VPN est révoqué ou remplacé par un autre VPN ;
- l'app plante.

TVSnex **ne la relance jamais tout seul** : il l'écrit dans le journal (*Surveillance arrêtée par la TV*) et attend que vous appuyiez de nouveau sur Start. Fermer le programme arrête aussi la surveillance sur la TV.

## 8. Non fiables et Fiables

Chaque destination (un domaine, ou une IP quand le nom est inconnu) est dans l'une des deux listes : **Non fiables** (toute nouvelle destination commence ici) et **Fiables** (celles que vous avez marquées comme fiables).

![Destinations non fiables](04-untrusted.png)

1. **✓ TRUST** déplace la destination dans la liste Fiables.
2. **Destination** : le domaine (TLS, HTTP ou DNS) ou l'IP. La couleur indique la dangerosité ([chapitre 9](#9-léchelle-de-dangerosité)).
3. **App** : l'app de la TV qui s'est connectée. *Système de la TV (root)* désigne des programmes natifs de la TV (par exemple le navigateur ou le HbbTV), *Résolveur DNS du système* les requêtes DNS d'Android.
4. **Rép.** : badges *tracker*, *malware* ou *tor* des listes de réputation.

Les autres colonnes : IP résolues, Ports, Conn, Trafic, Première et Dernière, Org / ASN. Clic sur un titre de colonne pour trier.

![Destinations fiables](05-trusted.png)

1. **✕ UNTRUST** remet la destination parmi les non fiables.
2. **✕ Retirer toute confiance** les remet toutes, après confirmation (irréversible).

La liste des fiables est enregistrée et vaut aussi pour les sessions suivantes.

## 9. L'échelle de dangerosité

Dans la liste Non fiables, chaque ligne a une couleur. TVSnex additionne des points pour chaque signal :

| Signal | Points |
|---|---|
| IP seule, sans nom | +1 |
| organisation inconnue (IP absente de la base ASN) | +1 |
| pays différent du vôtre | +1 |
| DNS chiffré (DoH/DoT) | +1 |
| port inhabituel (pas 80, 443, 53…) | +2 |
| fournisseur VPN (indicatif) | +3 |
| traceur / publicité listé | +4 |
| nœud de sortie Tor | +4 |
| malware listé | +5 |

Les signaux génériques atteignent au plus 3 points ; fuchsia et violet ne s'atteignent qu'avec les listes de réputation :

**0 blanc · 1 jaune · 2 orange · 3 rouge · 4 fuchsia · 5 violet**

Dans le cadre Détails, la ligne *dangerosité* explique quels signaux ont contribué.

## 10. Détails et Détail IP

Sélectionnez une ligne : le cadre **Détails** indique si la destination est fiable, les connexions (et combien sont ouvertes), protocoles, ports, les IP avec la source du nom, la dangerosité et les dernières connexions. **Détail IP** ouvre une fenêtre avec tout ce qu'on peut savoir sur l'IP.

![Détail IP](06-ip-detail.png)

1. Les informations recueillies : domaines vus sur cette IP, PTR (DNS inverse), plages cloud (AWS, Google, Azure, Cloudflare…), RDAP / WHOIS, certificat TLS (seulement si le *contact actif* est autorisé dans Réglages) et les services à clé API, s'ils sont configurés.
2. **Enregistrer le détail** enregistre le résultat dans un fichier texte. **Actualiser** relance la collecte.

PTR, domaines, listes cloud et RDAP ne contactent pas l'IP ; le certificat TLS si (le PC se connecte à l'IP).

## 11. Carte

![Carte](07-map.png)

La TV est dessinée à votre position ; de là part une ligne vers la ville de chaque destination : **verte** si fiable, colorée selon la dangerosité sinon. L'épaisseur augmente avec le trafic ; les points colorés sont le trafic sortant, les blancs le trafic entrant.

1. **Légende** : comptes, échelle de dangerosité et débit.
2. **+ / −** zoom (aussi à la molette ; glisser pour déplacer, double-clic pour rapprocher).
3. **⌖** demande à Windows votre position actuelle et y amène la carte. **⌂** revient à votre position, **◯** montre le monde entier.
4. **◐** colore les pays selon le trafic échangé.
5. **Toutes / Fiables / Non fiables** : quelles destinations dessiner.
6. **✦ Nouvelles connexions seulement** : à partir de ce moment, seules les connexions qui naissent ensuite.
7. **Apps sur la carte** : quelles apps afficher (**Tout afficher**, **Tout masquer**).

Clic sur une ligne ou un point : les détails de la destination. Les destinations proches sont regroupées dans une bulle avec le nombre d'IP. Clic droit › **Définir ma position ici**. **⧉** détache la carte dans une fenêtre séparée.

## 12. Graphe

![Graphe](08-graph.png)

Le graphe montre qui parle avec qui : **TV → app → organisation (ASN) → destination**.

1. **Légende** et conseils : clic pour mettre en évidence un nœud et ses voisins, double-clic sur une app ou une organisation pour replier ou déplier la branche, glisser les nœuds, molette pour le zoom.
2. **Disposition** : **Hiérarchique** (par défaut), **Organique**, **Circulaire**, **Grille**.

Les impulsions du trafic parcourent les liens comme sur la carte. Les organisations demandent la base ASN (Réglages).

## 13. Chronologie

![Chronologie](09-timeline.png)

Les octets par seconde de chaque app dans le temps : au-dessus de l'axe le trafic entrant (↓), en dessous le sortant (↑). On voit tout de suite quelle app fait du streaming et laquelle parle en arrière-plan. Choisissez la fenêtre (**2, 5, 15 ou 30 min**) ; clic sur une entrée de la légende pour masquer ou afficher une app ; survolez pour lire les valeurs.

## 14. DNS

![Requêtes DNS](10-dns.png)

1. **App** qui a fait la requête. Beaucoup apparaissent faites par le *Résolveur DNS du système* d'Android, pas par l'app.
2. **Domaine** demandé, avec le type (A, AAAA, HTTPS…) et les réponses.
3. **Résultat** et temps de réponse.

Avec le DNS privé (DoT) activé sur la TV, les requêtes ne sont pas visibles : le domaine vient quand même du TLS (SNI). **Vider** efface la liste.

## 15. Alertes

![Alertes](11-alerts.png)

1. **Type** : nouvelle destination non fiable, nouveau pays, port inhabituel, traceur/malware, Tor/VPN, DNS chiffré.
2. **Détail** de l'événement (App, Destination, IP et Port dans les autres colonnes).
3. **Vider** efface la liste.

## 16. Écran de la TV

**📺 Écran de la TV** affiche l'écran de la TV sur le PC et permet de la piloter à la souris et au clavier, avec scrcpy (à télécharger d'abord dans Réglages). Fonctionne aussi en Wi-Fi. Les boutons en haut envoient les touches Android : retour, accueil, apps récentes, marche, volume. Sur certaines TV, les contenus protégés des apps de streaming apparaissent noirs. Appuyez de nouveau sur le bouton (**Fermer l'écran**) pour la fermer.

## 17. Sessions, relecture, signets et export

Chaque surveillance, de Start à Stop, est enregistrée comme **session**.

![Sessions](12-sessions.png)

1. **TV et sessions** : les sessions enregistrées, groupées par TV, avec début, durée, connexions, non fiables, alertes et relecture. Sélectionnez-en une : le détail apparaît à droite.
2. **Comparer** : sélectionnez deux sessions avec **Ctrl+clic** et appuyez sur Comparer : destinations en commun, nouvelles et disparues, nouvelles apps, nouveaux pays.
3. **▶ Revoir** (surveillance arrêtée) : toutes les vues rejouent la session comme en direct. Dans la barre du bas : lecture/pause, vitesse 1x/10x/60x, le curseur du temps avec les signets et **■ Quitter la relecture**.
4. **Rapport** crée le rapport HTML de la session sélectionnée et l'ouvre dans le navigateur (pour un PDF : *Imprimer › Enregistrer en PDF*).

**🔖 Signet** (surveillance en cours) marque un moment avec une note, par exemple « Netflix ouvert », et une capture de la TV.

**Exporter CSV · JSON · pcapng** enregistre les connexions de la session (pcapng s'ouvre avec Wireshark, métadonnées seulement). **🗑 Tout effacer**, surveillance arrêtée, supprime les données de la session en cours ; les sessions enregistrées et la liste des fiables restent.

Carte, Graphe, Détails et Apps sur la carte ont le bouton **⧉** : le panneau se détache dans une fenêtre séparée (par exemple sur un second écran). **⇲ Rattacher** le remet en place.

## 18. Les journaux enregistrés sur la TV

L'app enregistre aussi sur la TV, dans `/sdcard/Android/data/com.tvsnex.agent/files/logs/` :

- `connections-AAAAMMJJ-hhmmss.csv` — une ligne par connexion : heure, app, nom de l'app, protocole, domaine, IP, port, source du domaine ;
- `events-AAAAMMJJ-hhmmss.jsonl` — tous les événements, un par ligne.

Pour les télécharger sur le PC, en ligne de commande : `python pc/tvsnex.py pull` (dans `pc/logs/`). Les fichiers tournent à 20 Mo et la TV en garde au plus 300 Mo ; désinstaller l'app les efface.

## 19. Infos et licences

Clic sur **Infos et licences** dans la barre du bas : version, auteur, licence (GPL-3.0), données et composants tiers avec leurs licences, et les **Conditions d'utilisation**.

![Infos et licences](16-about.png)

## 20. Problèmes fréquents

| Message | Que faire |
|---|---|
| Aucune TV connectée | Réglages › TV en Wi-Fi › Connecter, avec le débogage activé sur la TV ([chapitre 2](#2-activer-le-débogage-sur-la-tv)) ; ou branchez le câble USB et appuyez sur F5. |
| TV non autorisée | Confirmez « Autoriser le débogage ? » sur la TV en cochant « Toujours autoriser depuis cet ordinateur ». |
| échec de la connexion à … | Vérifiez l'IP de la TV et que le débogage réseau est activé ; TV et PC doivent être sur le même réseau. Après un redémarrage de la TV, le débogage réseau doit parfois être réactivé. |
| adb introuvable | Réglages › ADB › Télécharger / mettre à jour depuis Google. |
| Le VPN n'est pas actif | Si vous avez appuyé sur Annuler sur la TV, appuyez sur Stop puis Start. Si une demande de connexion VPN apparaît, confirmez-la ; si un autre VPN est actif, désactivez-le. |
| Surveillance arrêtée par la TV | La surveillance sur la TV s'est arrêtée (liaison perdue, débogage désactivé, plantage) : appuyez sur Start. |
| L'icône VPN n'apparaît pas | Réglages › Agent Android › Installer maintenant (accorde l'autorisation de superposition), puis Start. |
| App « Système de la TV (root) » | Certaines apps de la TV (par exemple RaiPlay ou le HbbTV sur Philips) tournent dans le navigateur natif de la TV : Android ne sait pas dire de quelle app il s'agit, mais le domaine est correct. |
| Position non détectée par Windows | Dans Windows, activez *Confidentialité et sécurité › Localisation* (services de localisation et accès pour les applications de bureau), ou choisissez la position d'un clic droit sur la carte. |
| Base des villes absente | Réglages › Base des villes des IP › Télécharger / mettre à jour. |
