# Builds the pages of loreoftcg.com, each in French and English. Run: python3 build.py
# The French addresses and privacy.html are used by the app and the Play listing: never rename them.
import hashlib
import re

M = '<a href="mailto:loreoftcg@gmail.com">loreoftcg@gmail.com</a>'


def fresh(html):
    # ?v=<empreinte> : un fichier modifié change d'adresse, sinon le navigateur garde l'ancien (vu le 23/12 : page neuve, vieux style)
    v = lambda m: f'{m[1]}?v={hashlib.sha256(open(m[1], "rb").read()).hexdigest()[:8]}"'
    return re.sub(r'(?<=")((?:img/)?[\w-]+\.(?:css|png|webp))"', v, html)


FLAGS = {
    'fr': '<svg viewBox="0 0 30 20" aria-hidden="true"><path fill="#fff" d="M0 0h30v20H0z"/><path fill="#002395" d="M0 0h10v20H0z"/><path fill="#ED2939" d="M20 0h10v20H20z"/></svg>',
    'en': '<svg viewBox="0 0 30 20" aria-hidden="true"><path fill="#012169" d="M0 0h30v20H0z"/><path stroke="#fff" stroke-width="4" d="m0 0 30 20M30 0 0 20"/><path stroke="#C8102E" stroke-width="1.6" d="m0 0 30 20M30 0 0 20"/><path stroke="#fff" stroke-width="6.6" d="M15 0v20M0 10h30"/><path stroke="#C8102E" stroke-width="4" d="M15 0v20M0 10h30"/></svg>',
}
T = {
    'fr': dict(home='./', privacy='confidentialite.html', privacy_t='Confidentialité', delete='suppression-compte.html', delete_t='Supprimer son compte', lang='Langue'),
    'en': dict(home='en.html', privacy='privacy.html', privacy_t='Privacy', delete='delete-account.html', delete_t='Delete your account', lang='Language'),
}

PAIRS = [
    {'fr': 'index.html', 'en': 'en.html'},
    {'fr': 'confidentialite.html', 'en': 'privacy.html'},
    {'fr': 'suppression-compte.html', 'en': 'delete-account.html'},
]


def page(lang, urls, title, desc, body):
    t = T[lang]
    url = lambda l: './' if urls[l] == 'index.html' else urls[l]
    pick = ''.join(
        f'<a href="{url(l)}" lang="{l}" hreflang="{l}" aria-label="{n}"{" aria-current=true" if l == lang else ""}>{FLAGS[l]}{l.upper()}</a>'
        for l, n in [('fr', 'Français'), ('en', 'English')])
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="https://loreoftcg.com/{url(l).removeprefix("./")}">' for l in urls)
    return fresh(f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{alt}<link rel="icon" href="favicon.png"><link rel="stylesheet" href="style.css"></head>
<body><header><div class="in"><img src="icon.png" alt=""><a href="{t['home']}">Lore of TCG</a>
<nav><a href="{t['privacy']}">{t['privacy_t']}</a><a href="{t['delete']}">{t['delete_t']}</a></nav>
<div class="lang" role="group" aria-label="{t['lang']}">{pick}</div></div></header>
<main>{body}</main>
<footer>© 2026 Lore of TCG · {M} · <a href="{t['privacy']}">{t['privacy_t']}</a></footer>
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
<p class="note">Lore of TCG est une application indépendante, non affiliée à Bandai, The Pokémon Company, Nintendo, Disney, Ravensburger, Riot Games, Konami, PSA, Cardmarket ni TCGplayer. Les noms et images des cartes appartiennent à leurs propriétaires respectifs.</p>
<p>Contact : {M}</p>'''

PRIVACY = f'''
<h1>Politique de confidentialité</h1>
<p><em>Dernière mise à jour : 1er janvier 2027</em> · <a href="privacy.html" lang="en">English version</a></p>
<p>Cette politique explique quelles données l’application <strong>Lore of TCG</strong> (Android et iOS) utilise, pourquoi, et comment les supprimer. En résumé : <strong>ta collection et tes photos restent sur ton téléphone</strong>, le compte est facultatif, aucune donnée n’est vendue, et la seule publicité est celle que tu choisis de regarder pour récupérer des scans.</p>
<h2>1. Sans compte</h2>
<p>L’application fonctionne sans compte. Ta collection, ta liste d’envies, tes réglages et le cache des cartes sont enregistrés <strong>uniquement sur ton téléphone</strong>. Si tu désinstalles l’app, ils sont effacés. Seule exception : si la sauvegarde automatique de ton téléphone est activée (Google ou iCloud), elle peut en garder une copie dans ton propre compte Google ou Apple. Nous n’y avons pas accès, et tu peux la couper ou l’effacer dans les réglages du téléphone.</p>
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
</table>
<p>Nous n’enregistrons ni ta collection, ni tes alertes de prix : ton téléphone vérifie lui-même les prix, environ une fois par jour, et affiche la notification.</p>
<h2>4. Abonnement Premium</h2>
<p>Les paiements sont gérés par <strong>Google Play</strong> ou l’<strong>App Store</strong> : nous ne voyons jamais tes coordonnées bancaires. Le service <strong>RevenueCat</strong> reçoit un identifiant anonyme (ou l’identifiant de ton compte si tu es connecté) et l’historique de tes achats, pour savoir si ton abonnement est actif.</p>
<h2>5. Prix et images des cartes</h2>
<p>Pour afficher les cartes, leurs images et leurs prix, et pour télécharger les fichiers de la reconnaissance par l’image, l’app contacte notre serveur de fichiers (cdn.loreoftcg.com, hébergé par Cloudflare), qui garde une copie des cartes des 5 jeux, notre site (loreoftcg.com, hébergé par GitHub) et des services publics de données sur les cartes (optcgapi.com, TCGdex, Lorcast, la galerie de cartes de Riot Games, Limitless TCG, Cardmarket, pokemontcg.io). Pendant le pré-grading d’une carte Pokémon, l’app télécharge aussi l’image du dos officiel sur le site du JCC Pokémon (tcg.pokemon.com) ; ta photo, elle, n’y est pas envoyée. Comme pour tout site web, ces services voient l’adresse IP de ton téléphone. Aucune donnée personnelle ne leur est envoyée.</p>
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
<p>{M}</p>'''

DELETE = '''
<h1>Supprimer son compte Lore of TCG</h1>
<p><a href="delete-account.html" lang="en">English version</a></p>
<h2>Depuis l’application</h2>
<ol><li>Ouvre Lore of TCG.</li><li>Touche la roue dentée en haut à droite (<strong>Réglages</strong>).</li><li>Touche <strong>Supprimer mon compte</strong> et confirme.</li></ol>
<h2>Sans l’application</h2>
<p>Écris à <a href="mailto:loreoftcg@gmail.com?subject=Suppression%20de%20compte">loreoftcg@gmail.com</a> depuis l’adresse e-mail de ton compte, avec pour objet « Suppression de compte ». Nous supprimons le compte sous 7 jours et te le confirmons.</p>
<h2>Ce qui est supprimé</h2>
<p>Définitivement : ton compte (adresse e-mail, identifiant Google), ta période d’essai et tes compteurs de scans. Seule reste l’empreinte chiffrée de l’identifiant du téléphone, sans lien avec toi ni ton compte, pour qu’une suppression ne redonne pas une période d’essai.</p>
<p>Ta collection n’est pas concernée : elle est enregistrée sur ton téléphone et disparaît quand tu désinstalles l’app (sauf dans la sauvegarde Google ou iCloud de ton téléphone, si elle est activée).</p>
<p>Un abonnement Premium en cours n’est pas annulé par la suppression du compte : annule-le dans Google Play (Paiements et abonnements) ou dans les réglages de ton iPhone.</p>'''

INDEX_EN = f'''
<section class="hero"><div>
<h1>Lore of TCG</h1><p class="lead">Scan your cards, track what your collection is worth and find out whether a card is worth grading.</p>
<span class="soon">Coming soon to Google Play and the App Store</span></div>
<img class="shot" src="img/en-home.webp" width="600" height="1228" alt="App home screen: collection value and most valuable cards"></section>
<div class="grid">
<div class="card"><h3>Scan</h3><p>Take a picture of your card: the app recognises it and adds it to your collection.</p></div>
<div class="card"><h3>Pre-grading</h3><p>Centering, corners, edges, surface: an estimate of the PSA grade before you send your card in.</p></div>
<div class="card"><h3>Collection value</h3><p>Market prices (Cardmarket, TCGplayer) updated every day, for every version of a card.</p></div>
<div class="card"><h3>5 games</h3><p>One Piece, Pokémon, Disney Lorcana, Riftbound and Yu-Gi-Oh!, including promos and alternate arts.</p></div>
</div>
<div class="shots">
<figure><img class="shot" src="img/en-set.webp" width="600" height="1228" loading="lazy" alt="Cards of a set, from most to least expensive"><figcaption>Every set, by price</figcaption></figure>
<figure><img class="shot" src="img/en-card.webp" width="600" height="1228" loading="lazy" alt="A card’s page with its Cardmarket price"><figcaption>The price of every card</figcaption></figure>
<figure><img class="shot" src="img/en-collection.webp" width="600" height="1228" loading="lazy" alt="Collection with 30-day market moves"><figcaption>Your collection and the market</figcaption></figure>
</div>
<p class="note">Lore of TCG is an independent app, not affiliated with or endorsed by Bandai, The Pokémon Company, Nintendo, Disney, Ravensburger, Riot Games, Konami, PSA, Cardmarket or TCGplayer. Card names and images belong to their respective owners.</p>
<p>Contact: {M}</p>'''

PRIVACY_EN = f'''
<h1>Privacy policy</h1>
<p><em>Last updated: January 1, 2027</em> · <a href="confidentialite.html" lang="fr">Version française</a></p>
<p>This policy explains what data the <strong>Lore of TCG</strong> app (Android and iOS) uses, why, and how to delete it. In short: <strong>your collection and your photos stay on your phone</strong>, an account is optional, no data is sold, and the only ads are the ones you choose to watch to get scans back.</p>
<h2>1. Without an account</h2>
<p>The app works without an account. Your collection, wishlist, settings and the card cache are stored <strong>only on your phone</strong>. They are erased when you uninstall the app. One exception: if your phone’s automatic backup is on (Google or iCloud), it may keep a copy in your own Google or Apple account. We have no access to it, and you can turn it off or erase it in the phone’s settings.</p>
<h2>2. Camera and photos</h2>
<p>The photos you take or choose to scan a card or estimate its grade are analysed <strong>directly on your phone</strong> (reading the text, measuring centering, corners and edges). They are never sent to our servers or to anyone else.</p>
<h2>3. Account (optional, Sign in with Google)</h2>
<p>If you create an account, we store on our server (hosted by Supabase):</p>
<table>
<tr><th>Data</th><th>Why</th></tr>
<tr><td>Your email address and Google user id</td><td>To sign you in and find your account</td></tr>
<tr><td>Your trial end date and the number of scans / pre-grades used</td><td>To apply the limits of the free version</td></tr>
<tr><td>A SHA-256 hash of your phone’s id, which cannot be reversed</td><td>One free trial per phone, against fraud</td></tr>
<tr><td>The rewarded ads you watched (count per day, Google’s transaction id)</td><td>To give your scans back, once per ad</td></tr>
</table>
<p>We store neither your collection nor your price alerts: your phone checks the prices itself, about once a day, and shows the notification.</p>
<h2>4. Premium subscription</h2>
<p>Payments are handled by <strong>Google Play</strong> or the <strong>App Store</strong>: we never see your payment details. The <strong>RevenueCat</strong> service receives an anonymous id (or your account id when you are signed in) and your purchase history, to know whether your subscription is active.</p>
<h2>5. Card prices and images</h2>
<p>To show cards, their images and prices, and to download the files used to recognise cards by picture, the app contacts our file server (cdn.loreoftcg.com, hosted by Cloudflare), which keeps a copy of the cards of all 5 games, our website (loreoftcg.com, hosted by GitHub) and public card data services (optcgapi.com, TCGdex, Lorcast, Riot Games’ card gallery, Limitless TCG, Cardmarket, pokemontcg.io). When you pre-grade a Pokémon card, the app also downloads the picture of the official card back from the Pokémon TCG website (tcg.pokemon.com); your photo is not sent there. Like any website, these services see your phone’s IP address. No personal data is sent to them.</p>
<h2>6. Ads (only if you ask)</h2>
<p>When your free scans or pre-grades run out, the app offers you an ad to watch to get some back. There are no other ads in the app. If you accept, the ad is provided by <strong>Google AdMob</strong>, which receives data from your phone (IP address, model, advertising ID) to show it, measure it and prevent fraud. In Europe, the app first asks for your consent (Google’s form); if you decline, ads are not personalised. You can change this choice in <strong>Settings → Ads: my privacy choices</strong>. See <a href="https://policies.google.com/technologies/partner-sites">how Google uses this data</a>. Premium subscribers never see ads.</p>
<h2>7. What we don’t do</h2>
<p>No other ads, no analytics, no tracking, no data sales.</p>
<h2>8. Retention and deletion</h2>
<p>Account data is kept as long as the account exists. You can delete it at any time in the app (<strong>Settings → Delete my account</strong>) or by writing to us: the data listed in section 3 is then erased, except the hash of your phone’s id, which is kept, unlinked from you and your account, so that deleting an account does not give a new free trial. See <a href="delete-account.html">Delete your account</a>.</p>
<h2>9. Your rights</h2>
<p>Under the GDPR, you may request access to, correction, deletion or portability of your data, and object to its processing, by writing to {M}. You may also lodge a complaint with your data protection authority (in France, the CNIL: cnil.fr).</p>
<h2>10. Children</h2>
<p>The app is not intended for children under 13 and does not knowingly collect their data.</p>
<h2>11. Contact</h2>
<p>{M}</p>'''

DELETE_EN = '''
<h1>Delete your Lore of TCG account</h1>
<p><a href="suppression-compte.html" lang="fr">Version française</a></p>
<h2>In the app</h2>
<ol><li>Open Lore of TCG.</li><li>Tap the gear icon at the top right (<strong>Settings</strong>).</li><li>Tap <strong>Delete my account</strong> and confirm.</li></ol>
<h2>Without the app</h2>
<p>Email <a href="mailto:loreoftcg@gmail.com?subject=Account%20deletion">loreoftcg@gmail.com</a> from your account’s email address, with the subject “Account deletion”. We delete the account within 7 days and confirm it to you.</p>
<h2>What is deleted</h2>
<p>Permanently: your account (email address, Google id), your trial and scan counters. Only the hash of the phone’s id stays, unlinked from you and your account, so that deleting an account does not give a new free trial.</p>
<p>Your collection is not affected: it is stored on your phone and disappears when you uninstall the app (except in your phone’s Google or iCloud backup, if it is on).</p>
<p>Deleting your account does not cancel an active Premium subscription: cancel it in Google Play (Payments &amp; subscriptions) or in your iPhone’s settings.</p>'''

for lang, name, title, desc, body in [
    ('fr', 'index.html', 'Lore of TCG : scan, cote et pré-grading de tes cartes',
     'Scanne tes cartes One Piece, Pokémon, Lorcana, Riftbound et Yu-Gi-Oh!, suis leur valeur et sache si elles valent le coup d’être gradées.', INDEX),
    ('en', 'en.html', 'Lore of TCG: scan, price and pre-grade your cards',
     'Scan your One Piece, Pokémon, Lorcana, Riftbound and Yu-Gi-Oh! cards, track their value and find out whether they are worth grading.', INDEX_EN),
    ('fr', 'confidentialite.html', 'Politique de confidentialité · Lore of TCG', 'Quelles données Lore of TCG utilise et comment les supprimer.', PRIVACY),
    ('en', 'privacy.html', 'Privacy policy · Lore of TCG', 'What data Lore of TCG uses and how to delete it.', PRIVACY_EN),
    ('fr', 'suppression-compte.html', 'Supprimer son compte · Lore of TCG', 'Comment supprimer ton compte Lore of TCG et quelles données sont effacées.', DELETE),
    ('en', 'delete-account.html', 'Delete your account · Lore of TCG', 'How to delete your Lore of TCG account and what data is erased.', DELETE_EN),
]:
    urls = next(u for u in PAIRS if u[lang] == name)
    open(name, 'w').write(page(lang, urls, title, desc, body))
