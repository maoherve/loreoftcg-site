# Builds the three static pages of loreoftcg.com. Run: python3 build.py
import hashlib
import re

M = '<a href="mailto:loreoftcg@gmail.com">loreoftcg@gmail.com</a>'


def fresh(html):
    # ?v=<empreinte> : un fichier modifié change d'adresse, sinon le navigateur garde l'ancien (vu le 23/12 : page neuve, vieux style)
    v = lambda m: f'{m[1]}?v={hashlib.sha256(open(m[1], "rb").read()).hexdigest()[:8]}"'
    return re.sub(r'(?<=")((?:img/)?[\w-]+\.(?:css|png|webp))"', v, html)


def page(title, desc, body):
    return fresh(f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="icon" href="favicon.png"><link rel="stylesheet" href="style.css"></head>
<body><header><div class="in"><img src="icon.png" alt=""><a href="./">Lore of TCG</a>
<nav><a href="confidentialite.html">Confidentialité</a><a href="suppression-compte.html">Supprimer son compte</a></nav></div></header>
<main>{body}</main>
<footer>© 2026 Lore of TCG · {M} · <a href="confidentialite.html">Confidentialité / Privacy</a></footer>
</body></html>
''')


INDEX = f'''
<section class="hero"><div>
<h1>Lore of TCG</h1><p class="lead">Scanne tes cartes, suis la valeur de ta collection et sache si une carte vaut le coup d’être gradée.</p>
<span class="soon">Bientôt sur Google Play et l’App Store</span></div>
<img class="shot" src="img/accueil.webp" width="600" height="1228" alt="Accueil de l’app : valeur de la collection et cartes les plus chères"></section>
<div class="grid">
<div class="card"><h3>Scan</h3><p>Prends ta carte en photo : l’app la reconnaît et l’ajoute à ta collection.</p></div>
<div class="card"><h3>Pré-grading</h3><p>Centrage, coins, bords, surface : une estimation de la note PSA avant d’envoyer ta carte.</p></div>
<div class="card"><h3>Valeur de la collection</h3><p>Les prix du marché (Cardmarket, TCGplayer) mis à jour chaque jour, toutes versions comprises.</p></div>
<div class="card"><h3>5 jeux</h3><p>One Piece, Pokémon, Disney Lorcana, Riftbound et Yu-Gi-Oh!, avec les promos et les versions alternatives.</p></div>
</div>
<div class="shots">
<figure><img class="shot" src="img/extension.webp" width="600" height="1228" loading="lazy" alt="Liste des cartes d’une extension, de la plus chère à la moins chère"><figcaption>Chaque extension, par prix</figcaption></figure>
<figure><img class="shot" src="img/carte.webp" width="600" height="1228" loading="lazy" alt="Fiche d’une carte avec son prix Cardmarket"><figcaption>Le prix de chaque carte</figcaption></figure>
<figure><img class="shot" src="img/collection.webp" width="600" height="1228" loading="lazy" alt="Collection avec les mouvements du marché sur 30 jours"><figcaption>Ta collection et le marché</figcaption></figure>
</div>
<h2>In English</h2>
<p>Lore of TCG scans your trading cards, tracks your collection’s value with daily market prices and tells you whether a card is worth grading. One Piece, Pokémon, Disney Lorcana, Riftbound and Yu-Gi-Oh!. Coming soon to Google Play and the App Store.</p>
<p class="note">Lore of TCG est une application indépendante, non affiliée à Bandai, The Pokémon Company, Nintendo, Disney, Ravensburger, Riot Games, Konami, PSA, Cardmarket ni TCGplayer. Les noms et images des cartes appartiennent à leurs propriétaires respectifs.<br>
Lore of TCG is an independent app, not affiliated with or endorsed by any of these companies.</p>
<p>Contact : {M}</p>'''

PRIVACY = f'''
<h1>Politique de confidentialité</h1>
<p><em>Dernière mise à jour : 24 décembre 2026</em> · <a href="#en">English version below</a></p>
<p>Cette politique explique quelles données l’application <strong>Lore of TCG</strong> (Android et iOS) utilise, pourquoi, et comment les supprimer. En résumé : <strong>ta collection et tes photos restent sur ton téléphone</strong>, le compte est facultatif, aucune donnée n’est vendue, et la seule publicité est celle que tu choisis de regarder pour récupérer des scans.</p>
<h2>1. Sans compte</h2>
<p>L’application fonctionne sans compte. Ta collection, ta liste d’envies, tes réglages et le cache des cartes sont enregistrés <strong>uniquement sur ton téléphone</strong>. Si tu désinstalles l’app, ils sont effacés.</p>
<h2>2. Appareil photo et photos</h2>
<p>Les photos que tu prends ou choisis pour scanner une carte ou estimer sa note sont analysées <strong>directement sur ton téléphone</strong> (lecture du texte, mesure du centrage, des coins et des bords). Elles ne sont jamais envoyées sur nos serveurs ni à un tiers.</p>
<h2>3. Compte (facultatif, connexion avec Google)</h2>
<p>Si tu crées un compte, nous enregistrons sur notre serveur (hébergé par Supabase) :</p>
<table>
<tr><th>Donnée</th><th>Pourquoi</th></tr>
<tr><td>Ton adresse e-mail et ton identifiant Google</td><td>Te connecter et retrouver ton compte</td></tr>
<tr><td>La date de fin de ta période d’essai et le nombre de scans / pré-gradings utilisés</td><td>Appliquer les limites de la version gratuite</td></tr>
<tr><td>Une empreinte chiffrée (SHA-256) de l’identifiant de ton téléphone, impossible à retrouver</td><td>Une seule période d’essai par téléphone, contre la fraude</td></tr>
<tr><td>Les pubs récompensées que tu as regardées (nombre par jour, identifiant de transaction de Google)</td><td>Te rendre tes scans, une fois par pub</td></tr>
<tr><td>Tes alertes de prix (carte suivie, prix visé)</td><td>Te prévenir quand une carte atteint ton prix</td></tr>
<tr><td>Le jeton de notification de ton téléphone et ta langue</td><td>T’envoyer ces alertes (via le service de notifications d’Expo)</td></tr>
</table>
<p>Nous n’enregistrons pas ta collection.</p>
<h2>4. Abonnement Premium</h2>
<p>Les paiements sont gérés par <strong>Google Play</strong> ou l’<strong>App Store</strong> : nous ne voyons jamais tes coordonnées bancaires. Le service <strong>RevenueCat</strong> reçoit un identifiant anonyme (ou l’identifiant de ton compte si tu es connecté) et l’historique de tes achats, pour savoir si ton abonnement est actif.</p>
<h2>5. Prix et images des cartes</h2>
<p>Pour afficher les cartes, leurs images et leurs prix, et pour télécharger les fichiers de la reconnaissance par l’image, l’app contacte notre serveur de fichiers (cdn.loreoftcg.com, hébergé par Cloudflare), qui garde une copie des cartes des 5 jeux, notre site (loreoftcg.com, hébergé par GitHub) et des services publics de données sur les cartes (optcgapi.com, TCGdex, Lorcast, la galerie de cartes de Riot Games, Limitless TCG, Cardmarket, pokemontcg.io). Comme pour tout site web, ces services voient l’adresse IP de ton téléphone. Aucune donnée personnelle ne leur est envoyée.</p>
<h2>6. Publicité (seulement si tu la demandes)</h2>
<p>Quand tes scans ou pré-gradings gratuits sont épuisés, l’app te propose de regarder une publicité pour en récupérer. Il n’y a aucune autre publicité dans l’app. Si tu acceptes, la publicité est fournie par <strong>Google AdMob</strong>, qui reçoit des données de ton téléphone (adresse IP, modèle, identifiant publicitaire) pour l’afficher, la mesurer et lutter contre la fraude. En Europe, l’app te demande d’abord ton consentement (formulaire de Google) ; si tu refuses, les publicités ne sont pas personnalisées. Tu peux changer ce choix dans <strong>Réglages → Publicité : mes choix de confidentialité</strong>. Voir <a href="https://policies.google.com/technologies/partner-sites">comment Google utilise ces données</a>. Les abonnés Premium ne voient jamais de publicité.</p>
<h2>7. Ce que nous ne faisons pas</h2>
<p>Pas d’autre publicité, pas d’outil de mesure d’audience, pas de pistage, pas de revente de données.</p>
<h2>8. Durée de conservation et suppression</h2>
<p>Les données du compte sont gardées tant que le compte existe. Tu peux le supprimer à tout moment dans l’app (<strong>Réglages → Supprimer mon compte</strong>) ou en nous écrivant : les données listées au point 3 sont alors effacées, sauf l’empreinte chiffrée de l’identifiant de ton téléphone : elle est gardée, sans lien avec toi ni ton compte, pour qu’une suppression ne redonne pas une période d’essai. Voir <a href="suppression-compte.html">Supprimer son compte</a>.</p>
<h2>9. Tes droits</h2>
<p>Conformément au RGPD, tu peux demander l’accès, la rectification, la suppression ou la portabilité de tes données, et t’opposer à leur traitement, en écrivant à {M}. Tu peux aussi saisir la CNIL (cnil.fr).</p>
<h2>10. Enfants</h2>
<p>L’application ne s’adresse pas aux enfants de moins de 13 ans et ne collecte pas sciemment leurs données.</p>
<h2>11. Contact</h2>
<p>{M}</p>
<hr id="en">
<h1>Privacy policy</h1>
<p><em>Last updated: December 24, 2026</em></p>
<p>In short: <strong>your collection and your photos stay on your phone</strong>, an account is optional, no data is sold, and the only ads are the ones you choose to watch to get scans back.</p>
<h2>Without an account</h2><p>Your collection, wishlist and settings are stored only on your phone and are erased when you uninstall the app.</p>
<h2>Camera and photos</h2><p>Photos used to scan or pre-grade a card are analyzed on your phone and are never uploaded.</p>
<h2>Optional account (Sign in with Google)</h2><p>We store on our server (hosted by Supabase): your email address and Google user id, your trial end date and free-tier usage counters, a SHA-256 hash of your phone’s id (one free trial per phone, against fraud), the rewarded ads you watched (count per day and Google’s transaction id), your price alerts, and your phone’s notification token and language (alerts are sent through Expo’s push service). We do not store your collection.</p>
<h2>Premium subscription</h2><p>Payments are handled by Google Play or the App Store; we never see your payment details. RevenueCat receives an anonymous id (or your account id when signed in) and your purchase history to check your subscription.</p>
<h2>Card data</h2><p>Card images and prices, and the files used to recognize cards by picture, come from our file server (cdn.loreoftcg.com, hosted by Cloudflare), which keeps a copy of the cards of all 5 games, from our website (loreoftcg.com, hosted by GitHub) and from public card data services (optcgapi.com, TCGdex, Lorcast, Riot Games' card gallery, Limitless TCG, Cardmarket, pokemontcg.io), which see your IP address like any website. No personal data is sent to them.</p>
<h2>Ads (only if you ask)</h2><p>When your free scans or pre-grades run out, the app offers an ad to watch to get some back; there are no other ads. If you accept, the ad comes from <strong>Google AdMob</strong>, which receives data from your phone (IP address, model, advertising ID) to show and measure it and to prevent fraud. In Europe the app first asks for your consent (Google’s form); if you decline, ads are not personalized. You can change your choice in <strong>Settings → Ads: my privacy choices</strong>. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses this data</a>. Premium subscribers never see ads.</p>
<h2>What we don’t do</h2><p>No other ads, no analytics, no tracking, no data sales.</p>
<h2>Retention and deletion</h2><p>Account data is kept while the account exists. Delete it anytime in the app (<strong>Settings → Delete my account</strong>) or by email; all account data is then erased, except the hash of your phone’s id, which is kept, unlinked from you and your account, so that deleting an account does not give a new free trial.</p>
<h2>Your rights</h2><p>Under the GDPR you may request access, correction, deletion or portability of your data, or object to its processing, at {M}.</p>
<h2>Contact</h2><p>{M}</p>'''

DELETE = '''
<h1>Supprimer son compte Lore of TCG</h1>
<h2>Depuis l’application</h2>
<ol><li>Ouvre Lore of TCG.</li><li>Touche la roue dentée en haut à droite (<strong>Réglages</strong>).</li><li>Touche <strong>Supprimer mon compte</strong> et confirme.</li></ol>
<h2>Sans l’application</h2>
<p>Écris à <a href="mailto:loreoftcg@gmail.com?subject=Suppression%20de%20compte">loreoftcg@gmail.com</a> depuis l’adresse e-mail de ton compte, avec pour objet « Suppression de compte ». Nous supprimons le compte sous 7 jours et te le confirmons.</p>
<h2>Ce qui est supprimé</h2>
<p>Définitivement : ton compte (adresse e-mail, identifiant Google), ta période d’essai et tes compteurs de scans, tes alertes de prix et les jetons de notification de tes téléphones. Seule reste l’empreinte chiffrée de l’identifiant du téléphone, sans lien avec toi ni ton compte, pour qu’une suppression ne redonne pas une période d’essai.</p>
<p>Ta collection n’est pas concernée : elle est enregistrée sur ton téléphone uniquement et disparaît quand tu désinstalles l’app.</p>
<p>Un abonnement Premium en cours n’est pas annulé par la suppression du compte : annule-le dans Google Play (Paiements et abonnements) ou dans les réglages de ton iPhone.</p>
<hr>
<h2>Delete your account (English)</h2>
<p>In the app: <strong>Settings</strong> (gear icon, top right) → <strong>Delete my account</strong>. Or email <a href="mailto:loreoftcg@gmail.com?subject=Account%20deletion">loreoftcg@gmail.com</a> from your account’s address; we delete it within 7 days. Your email, Google id, trial and usage counters, price alerts and notification tokens are deleted permanently. Only the hash of the phone’s id stays, unlinked from you and your account, so that deleting an account does not give a new free trial. Cancel any Premium subscription separately in Google Play or your iPhone settings.</p>'''

for name, title, desc, body in [
    ('index.html', 'Lore of TCG : scan, cote et pré-grading de tes cartes',
     'Scanne tes cartes One Piece, Pokémon, Lorcana, Riftbound et Yu-Gi-Oh!, suis leur valeur et sache si elles valent le coup d’être gradées.', INDEX),
    ('confidentialite.html', 'Politique de confidentialité · Lore of TCG', 'Quelles données Lore of TCG utilise et comment les supprimer.', PRIVACY),
    ('suppression-compte.html', 'Supprimer son compte · Lore of TCG', 'Comment supprimer ton compte Lore of TCG et quelles données sont effacées.', DELETE),
]:
    open(name, 'w').write(page(title, desc, body))
open('privacy.html', 'w').write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=confidentialite.html#en"><a href="confidentialite.html#en">Privacy policy</a>\n')
