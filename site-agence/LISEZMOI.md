# Site agence SOFT4DZ (soft4dz.com)

Site statique HTML/CSS/JS en trois langues : `/` (français), `/ar/` (arabe, de droite à gauche), `/en/` (anglais).

## Modifier les textes
Tous les textes sont dans `build.py` (un bloc par langue). Après modification :

    python3 build.py

Les éléments entre crochets, encadrés en pointillés orange sur la page, sont à remplir :
prix « à partir de », noms et descriptions des logiciels, projet client, témoignages réels.

## Mettre en ligne (cPanel)
1. **Ne pas écraser la boutique actuelle** : déplacer d'abord la boutique vers `store.soft4dz.com`, avec des redirections 301.
2. Pour tester, créer un sous-domaine (ex. `nouveau.soft4dz.com`) et y déposer le contenu du zip.
3. Une fois validé, déposer le contenu dans `public_html/` du domaine principal.
4. Activer le SSL (AutoSSL). Le fichier `.htaccess` force déjà HTTPS et le domaine sans www.
5. Vérifier que l'adresse `no-reply@soft4dz.com` existe dans cPanel (Comptes e-mail), sinon le formulaire de devis ne pourra pas envoyer.
6. Déclarer `https://soft4dz.com/sitemap.xml` dans Google Search Console.
