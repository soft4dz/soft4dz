"""Génère le site racine soft4dz.com : index.html (FR), ar/index.html, en/index.html.

Charte « Djazaïr — Zellige bleu ». Usage : python3 build.py
"""
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
WA = "213550312783"
DOMAIN = "https://soft4dz.com"

ICON = {
    "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    "cart": '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
    "cap": '<path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
    "play": '<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m10 9 5 3-5 3V9Z"/>',
    "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15 15 0 0 1 0 20 15 15 0 0 1 0-20"/>',
    "key": '<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/><path d="m9 12 2 2 4-4"/>',
    "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
}
ARR = '<svg class="arr" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'


def ic(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'


T = {
"fr": {
  "dir": "ltr", "og": "fr_DZ",
  "title": "SOFT4DZ : sites web et logiciels sur mesure à Alger",
  "desc": "Agence SOFT4DZ à Staoueli : sites vitrines, boutiques en ligne avec paiement CIB et Edahabia, applications web et logiciels de gestion pour les entreprises algériennes, en arabe, français et anglais.",
  "spaces": ["Agence", "Boutique", "Formation", "Académie"],
  "nav": ["Services", "Méthode", "Réalisations", "Formation", "Académie", "Boutique"],
  "cta": "Demander un devis", "menu_more": "Nos autres espaces", "menu": "Menu",
  "kick": "Agence digitale à Staoueli, Alger",
  "h1": "Sites web et logiciels <em>sur mesure</em> pour les entreprises algériennes",
  "lead": "Nous concevons des sites vitrines, des boutiques en ligne et des logiciels de gestion, avec paiement CIB et Edahabia et des versions en arabe, français et anglais.",
  "wa": "Écrire sur WhatsApp",
  "facts": [("CIB · Edahabia · CCP", "paiement en ligne"), ("عربي · FR · EN", "sites trilingues"), ("7j/7, 9 h – 23 h", "support WhatsApp")],
  "tag": ("En ligne", "Nos plateformes, en production"),
  "shots_alt": ["Boutique SOFT4DZ", "Site de formation SOFT4DZ", "Suivi de commande en direct", "Back-office des commandes"],
  "univ_t": ("Nos univers", "Un partenaire pour tout votre numérique", "Développement, boutique, formation et académie : quatre espaces SOFT4DZ, un seul compte client."),
  "univ": [
    ("code", "var(--pri)", "Développement", "Sites, applications et logiciels sur mesure pour votre entreprise.", "Demander un devis", "#devis", "soft4dz.com", True),
    ("cart", "var(--safran)", "Boutique", "Licences Windows et Office, antivirus et abonnements.", "Visiter la boutique", "https://store.soft4dz.com", "store.soft4dz.com", False),
    ("cap", "var(--tq)", "Formation", "Sessions en présentiel à Alger, pour particuliers et équipes.", "Voir les sessions", "https://formation.soft4dz.com", "formation.soft4dz.com", False),
    ("play", "var(--rouge)", "Académie", "Cours en ligne et certificats, à votre rythme.", "Voir les cours", "https://academie.soft4dz.com", "academie.soft4dz.com", False),
  ],
  "svc_t": ("Services", "Ce que nous développons", "Survolez un service pour voir un écran que nous avons construit. Chaque projet est chiffré sur devis."),
  "svc": [
    ("vitrine", "Site vitrine", "Présente votre activité en arabe, français et anglais, et se trouve sur Google.", "formation.webp"),
    ("boutique", "Boutique en ligne", "Encaisse par carte CIB, Edahabia ou versement CCP, en dinars.", "boutique-arabe.webp"),
    ("appli", "Application web", "Espace client, réservations ou suivi de commande mis à jour en direct.", "suivi-commande.webp"),
    ("gestion", "Logiciel de gestion", "Commandes, stock, clients et exports réunis dans un back-office.", "admin-commandes.webp"),
  ],
  "quote": "Sur devis",
  "met_t": ("Méthode", "Votre projet en 3 étapes", "Vous voyez le résultat à chaque étape avant de passer à la suivante."),
  "met": [
    ("Étape 1", "Devis et maquette", "Vous décrivez le projet, nous le chiffrons, puis vous validez une maquette avant la première ligne de code.", "maquette.webp"),
    ("Étape 2", "Développement", "Nous construisons le site et son back-office, comme la fiche produit trilingue de notre boutique.", "admin-produit.webp"),
    ("Étape 3", "Mise en ligne et suivi", "Hébergement, sauvegardes et mises à jour, avec un support WhatsApp tous les jours de 9 h à 23 h.", "formation-programme.webp"),
  ],
  "why_t": ("Pourquoi SOFT4DZ", "Pensé pour l'Algérie", "Ce que nous utilisons chaque jour sur nos propres plateformes, nous le livrons à nos clients."),
  "why": [
    ("card", "Paiement algérien", "CIB, Edahabia et CCP : déjà intégrés et utilisés sur notre boutique."),
    ("globe", "Arabe, français, anglais", "Une vraie mise en page arabe de droite à gauche, pas une simple traduction."),
    ("key", "Vous restez propriétaire", "Code, nom de domaine et données vous appartiennent à la fin du projet."),
    ("shield", "Suivi après livraison", "Hébergement, sauvegardes et support WhatsApp 7j/7 de 9 h à 23 h."),
  ],
  "cases_t": ("Réalisations", "Nos plateformes en production"),
  "cases": [
    ("store.webp", "E-commerce · Paiement en ligne", "SOFT4DZ Store", "Boutique de licences et d'abonnements : paiement CIB et Edahabia, livraison automatique, trois langues.", ["CIB / Edahabia", "FR · AR · EN"]),
    ("formation.webp", "Site événementiel", "SOFT4DZ Formation", "Inscriptions aux formations en présentiel à Alger : programme, sessions, paiement.", ["Inscriptions", "Responsive"]),
    ("admin-commandes.webp", "Logiciel de gestion", "Back-office de la boutique", "Commandes, statuts de paiement, stock de clés et export CSV, en un seul écran.", ["Commandes", "Stock"]),
  ],
  "faq_t": ("Questions", "Questions fréquentes"),
  "faq": [
    ("Combien coûte un site web ?", "Le prix dépend des pages et des fonctions. Le devis est gratuit et détaille chaque poste avant le début du travail."),
    ("Pouvez-vous intégrer CIB et Edahabia ?", "Oui. Notre propre boutique encaisse déjà par CIB, Edahabia et versement CCP."),
    ("Le site sera-t-il en arabe ?", "Oui, si vous le souhaitez : arabe de droite à gauche, français et anglais, gérés depuis le même back-office."),
    ("Qui est propriétaire du site ?", "Vous. Le code, le nom de domaine et les données vous appartiennent à la fin du projet."),
    ("Pouvez-vous reprendre un site existant ?", "Oui. Nous partons de votre site actuel, de ses textes et de ses données, puis nous le refaisons ou le corrigeons."),
    ("Travaillez-vous hors d'Alger ?", "Oui. Les échanges se font sur WhatsApp et en visio, partout en Algérie."),
  ],
  "ct": ("Devis gratuit", "Parlons de votre projet", "Décrivez-le en quelques lignes : nous revenons vers vous avec des questions ou un premier chiffrage."),
  "ct_info": [("chat", "WhatsApp : 0550 31 27 83"), ("mail", "contact@soft4dz.com"), ("pin", "Staoueli, Alger"), ("clock", "Tous les jours, 9 h – 23 h")],
  "f": {"name": "Nom", "email": "E-mail", "phone": "Téléphone ou WhatsApp", "type": "Type de projet",
        "types": ["Site vitrine", "Boutique en ligne", "Application web", "Logiciel de gestion", "Autre"],
        "budget": "Budget prévu", "budgets": ["Je ne sais pas encore", "Moins de 100 000 DA", "100 000 – 300 000 DA", "300 000 – 1 000 000 DA", "Plus de 1 000 000 DA"],
        "msg": "Votre projet", "note": "Vos informations servent uniquement à vous répondre."},
  "ft_desc": "Sites web, logiciels sur mesure, boutique et formation, à Alger.",
  "ft_cols": ["Services", "Nos espaces", "Contact"],
  "rights": "Tous droits réservés.",
  "wa_msg": "Bonjour SOFT4DZ, je souhaite un devis pour un projet.",
},
"ar": {
  "dir": "rtl", "og": "ar_DZ",
  "title": "SOFT4DZ: مواقع ويب وبرمجيات حسب الطلب في الجزائر العاصمة",
  "desc": "وكالة SOFT4DZ في اسطاوالي: مواقع تعريفية، متاجر إلكترونية بالدفع عبر CIB والذهبية، تطبيقات ويب وبرامج تسيير للمؤسسات الجزائرية، بالعربية والفرنسية والإنجليزية.",
  "spaces": ["الوكالة", "المتجر", "التكوين", "الأكاديمية"],
  "nav": ["الخدمات", "المنهجية", "أعمالنا", "التكوين", "الأكاديمية", "المتجر"],
  "cta": "اطلب عرض سعر", "menu_more": "فضاءاتنا الأخرى", "menu": "القائمة",
  "kick": "وكالة رقمية في اسطاوالي، الجزائر العاصمة",
  "h1": "مواقع ويب وبرمجيات <em>حسب الطلب</em> للمؤسسات الجزائرية",
  "lead": "نصمّم مواقع تعريفية ومتاجر إلكترونية وبرامج تسيير، مع الدفع عبر CIB والذهبية ونسخ بالعربية والفرنسية والإنجليزية.",
  "wa": "راسلنا على واتساب",
  "facts": [("CIB · الذهبية · CCP", "دفع إلكتروني"), ("عربي · FR · EN", "مواقع بثلاث لغات"), ("7/7، 9 – 23 سا", "دعم عبر واتساب")],
  "tag": ("قيد التشغيل", "منصاتنا الخاصة"),
  "shots_alt": ["متجر SOFT4DZ", "موقع تكوين SOFT4DZ", "تتبع الطلب مباشرة", "لوحة تسيير الطلبات"],
  "univ_t": ("فضاءاتنا", "شريك واحد لكل احتياجاتك الرقمية", "التطوير والمتجر والتكوين والأكاديمية: أربعة فضاءات SOFT4DZ بحساب زبون واحد."),
  "univ": [
    ("code", "var(--pri)", "التطوير", "مواقع وتطبيقات وبرمجيات حسب الطلب لمؤسستك.", "اطلب عرض سعر", "#devis", "soft4dz.com", True),
    ("cart", "var(--safran)", "المتجر", "تراخيص Windows وOffice، مضادات الفيروسات والاشتراكات.", "زر المتجر", "https://store.soft4dz.com/ar", "store.soft4dz.com", False),
    ("cap", "var(--tq)", "التكوين", "دورات حضورية في الجزائر العاصمة للأفراد والفرق.", "اطّلع على الدورات", "https://formation.soft4dz.com", "formation.soft4dz.com", False),
    ("play", "var(--rouge)", "الأكاديمية", "دروس عبر الإنترنت وشهادات، بالوتيرة التي تناسبك.", "اطّلع على الدروس", "https://academie.soft4dz.com", "academie.soft4dz.com", False),
  ],
  "svc_t": ("الخدمات", "ما نطوّره لك", "مرّر على خدمة لترى شاشة أنجزناها. كل مشروع يُسعَّر حسب عرض السعر."),
  "svc": [
    ("vitrine", "موقع تعريفي", "يعرّف بنشاطك بالعربية والفرنسية والإنجليزية ويظهر على Google.", "formation.webp"),
    ("boutique", "متجر إلكتروني", "يستلم الدفع ببطاقة CIB أو الذهبية أو حوالة CCP، بالدينار.", "boutique-arabe.webp"),
    ("appli", "تطبيق ويب", "فضاء زبائن، حجوزات أو تتبع طلبات يتحدّث مباشرة.", "suivi-commande.webp"),
    ("gestion", "برنامج تسيير", "الطلبات والمخزون والزبائن والتصدير في لوحة تسيير واحدة.", "admin-commandes.webp"),
  ],
  "quote": "حسب عرض السعر",
  "met_t": ("المنهجية", "مشروعك في 3 مراحل", "ترى النتيجة في كل مرحلة قبل الانتقال إلى التالية."),
  "met": [
    ("المرحلة 1", "عرض السعر والنموذج", "تصف المشروع، نقدّر تكلفته، ثم تصادق على نموذج التصميم قبل أول سطر برمجي.", "maquette.webp"),
    ("المرحلة 2", "التطوير", "نبني الموقع ولوحة تسييره، مثل بطاقة المنتج ثلاثية اللغة في متجرنا.", "admin-produit.webp"),
    ("المرحلة 3", "الإطلاق والمتابعة", "استضافة ونسخ احتياطية وتحديثات، مع دعم عبر واتساب كل يوم من 9 إلى 23 سا.", "formation-programme.webp"),
  ],
  "why_t": ("لماذا SOFT4DZ", "مصمَّم للجزائر", "ما نستعمله يوميًا في منصاتنا الخاصة، نسلّمه لزبائننا."),
  "why": [
    ("card", "الدفع الجزائري", "CIB والذهبية وCCP: مدمجة ومستعملة في متجرنا."),
    ("globe", "عربي، فرنسي، إنجليزي", "تصميم عربي حقيقي من اليمين إلى اليسار، وليس مجرد ترجمة."),
    ("key", "تبقى المالك", "الكود واسم النطاق والبيانات ملك لك عند نهاية المشروع."),
    ("shield", "متابعة بعد التسليم", "استضافة ونسخ احتياطية ودعم عبر واتساب 7/7 من 9 إلى 23 سا."),
  ],
  "cases_t": ("أعمالنا", "منصاتنا قيد التشغيل"),
  "cases": [
    ("store.webp", "تجارة إلكترونية · دفع عبر الإنترنت", "متجر SOFT4DZ", "متجر للتراخيص والاشتراكات: دفع CIB والذهبية، تسليم آلي، ثلاث لغات.", ["CIB / الذهبية", "عربي · FR · EN"]),
    ("formation.webp", "موقع فعاليات", "تكوين SOFT4DZ", "التسجيل في الدورات الحضورية بالجزائر العاصمة: البرنامج، المواعيد، الدفع.", ["تسجيلات", "متجاوب"]),
    ("admin-commandes.webp", "برنامج تسيير", "لوحة تسيير المتجر", "الطلبات وحالات الدفع ومخزون المفاتيح والتصدير في شاشة واحدة.", ["الطلبات", "المخزون"]),
  ],
  "faq_t": ("أسئلة", "الأسئلة الشائعة"),
  "faq": [
    ("كم يكلف موقع الويب؟", "يعتمد السعر على الصفحات والوظائف. عرض السعر مجاني ويفصّل كل بند قبل بدء العمل."),
    ("هل يمكنكم دمج CIB والذهبية؟", "نعم. متجرنا يستلم الدفع فعلًا عبر CIB والذهبية وحوالة CCP."),
    ("هل سيكون الموقع بالعربية؟", "نعم إن رغبت: عربي من اليمين إلى اليسار، فرنسي وإنجليزي، من نفس لوحة التسيير."),
    ("من يملك الموقع؟", "أنت. الكود واسم النطاق والبيانات ملك لك عند نهاية المشروع."),
    ("هل يمكنكم إعادة بناء موقع موجود؟", "نعم. ننطلق من موقعك الحالي ونصوصه وبياناته، ثم نعيد بناءه أو نصلحه."),
    ("هل تعملون خارج الجزائر العاصمة؟", "نعم. التواصل عبر واتساب والفيديو، في كل أنحاء الجزائر."),
  ],
  "ct": ("عرض سعر مجاني", "لنتحدث عن مشروعك", "صفه في بضعة أسطر: نعود إليك بأسئلة أو بتقدير أولي."),
  "ct_info": [("chat", "واتساب: 0550 31 27 83"), ("mail", "contact@soft4dz.com"), ("pin", "اسطاوالي، الجزائر العاصمة"), ("clock", "كل يوم، 9 – 23 سا")],
  "f": {"name": "الاسم", "email": "البريد الإلكتروني", "phone": "الهاتف أو واتساب", "type": "نوع المشروع",
        "types": ["موقع تعريفي", "متجر إلكتروني", "تطبيق ويب", "برنامج تسيير", "آخر"],
        "budget": "الميزانية المتوقعة", "budgets": ["لا أعرف بعد", "أقل من 100 000 دج", "100 000 – 300 000 دج", "300 000 – 1 000 000 دج", "أكثر من 1 000 000 دج"],
        "msg": "مشروعك", "note": "تُستعمل معلوماتك للرد عليك فقط."},
  "ft_desc": "مواقع ويب وبرمجيات حسب الطلب ومتجر وتكوين، في الجزائر العاصمة.",
  "ft_cols": ["الخدمات", "فضاءاتنا", "اتصل بنا"],
  "rights": "جميع الحقوق محفوظة.",
  "wa_msg": "مرحبًا SOFT4DZ، أريد عرض سعر لمشروع.",
},
"en": {
  "dir": "ltr", "og": "en_US",
  "title": "SOFT4DZ: custom websites and software in Algiers",
  "desc": "SOFT4DZ, a web agency in Staoueli: business websites, online stores with CIB and Edahabia payments, web apps and business software for Algerian companies, in Arabic, French and English.",
  "spaces": ["Agency", "Store", "Training", "Academy"],
  "nav": ["Services", "Process", "Work", "Training", "Academy", "Store"],
  "cta": "Get a quote", "menu_more": "Our other spaces", "menu": "Menu",
  "kick": "Digital agency in Staoueli, Algiers",
  "h1": "Custom websites and software <em>built for</em> Algerian businesses",
  "lead": "We build business websites, online stores and management software, with CIB and Edahabia payments and Arabic, French and English versions.",
  "wa": "Message us on WhatsApp",
  "facts": [("CIB · Edahabia · CCP", "online payment"), ("عربي · FR · EN", "trilingual sites"), ("7 days, 9am – 11pm", "WhatsApp support")],
  "tag": ("Live", "Our own platforms"),
  "shots_alt": ["SOFT4DZ Store", "SOFT4DZ Training site", "Live order tracking", "Order back office"],
  "univ_t": ("Our spaces", "One partner for all things digital", "Development, store, training and academy: four SOFT4DZ spaces, one customer account."),
  "univ": [
    ("code", "var(--pri)", "Development", "Custom websites, apps and software for your business.", "Get a quote", "#devis", "soft4dz.com", True),
    ("cart", "var(--safran)", "Store", "Windows and Office licences, antivirus and subscriptions.", "Visit the store", "https://store.soft4dz.com/en", "store.soft4dz.com", False),
    ("cap", "var(--tq)", "Training", "In-person sessions in Algiers for individuals and teams.", "See sessions", "https://formation.soft4dz.com", "formation.soft4dz.com", False),
    ("play", "var(--rouge)", "Academy", "Online courses and certificates, at your own pace.", "See courses", "https://academie.soft4dz.com", "academie.soft4dz.com", False),
  ],
  "svc_t": ("Services", "What we build", "Hover a service to see a screen we built. Every project is priced by quote."),
  "svc": [
    ("vitrine", "Business website", "Presents your business in Arabic, French and English, and gets found on Google.", "formation.webp"),
    ("boutique", "Online store", "Takes CIB, Edahabia or CCP payments, in dinars.", "boutique-arabe.webp"),
    ("appli", "Web application", "Customer areas, bookings or live order tracking.", "suivi-commande.webp"),
    ("gestion", "Management software", "Orders, stock, customers and exports in one back office.", "admin-commandes.webp"),
  ],
  "quote": "By quote",
  "met_t": ("Process", "Your project in 3 steps", "You see the result at each step before moving to the next."),
  "met": [
    ("Step 1", "Quote and mockup", "You describe the project, we price it, then you approve a mockup before any code is written.", "maquette.webp"),
    ("Step 2", "Development", "We build the site and its back office, like the trilingual product page of our own store.", "admin-produit.webp"),
    ("Step 3", "Launch and support", "Hosting, backups and updates, with WhatsApp support every day from 9am to 11pm.", "formation-programme.webp"),
  ],
  "why_t": ("Why SOFT4DZ", "Built for Algeria", "What we use every day on our own platforms is what we deliver to clients."),
  "why": [
    ("card", "Algerian payments", "CIB, Edahabia and CCP: already integrated and running on our store."),
    ("globe", "Arabic, French, English", "A real right-to-left Arabic layout, not just a translation."),
    ("key", "You own it", "Code, domain name and data are yours at the end of the project."),
    ("shield", "Support after launch", "Hosting, backups and WhatsApp support 7 days a week, 9am to 11pm."),
  ],
  "cases_t": ("Work", "Our platforms, live"),
  "cases": [
    ("store.webp", "E-commerce · Online payment", "SOFT4DZ Store", "Licence and subscription store: CIB and Edahabia payments, automatic delivery, three languages.", ["CIB / Edahabia", "FR · AR · EN"]),
    ("formation.webp", "Event website", "SOFT4DZ Training", "Sign-ups for in-person training in Algiers: programme, sessions, payment.", ["Sign-ups", "Responsive"]),
    ("admin-commandes.webp", "Management software", "Store back office", "Orders, payment status, licence stock and CSV export on one screen.", ["Orders", "Stock"]),
  ],
  "faq_t": ("Questions", "Frequently asked questions"),
  "faq": [
    ("How much does a website cost?", "It depends on the pages and features. The quote is free and itemised before any work starts."),
    ("Can you integrate CIB and Edahabia?", "Yes. Our own store already takes CIB, Edahabia and CCP payments."),
    ("Will the site be in Arabic?", "Yes, if you want: right-to-left Arabic, French and English, managed from one back office."),
    ("Who owns the website?", "You do. Code, domain name and data are yours at the end of the project."),
    ("Can you rebuild an existing site?", "Yes. We start from your current site, its content and data, then rebuild or fix it."),
    ("Do you work outside Algiers?", "Yes. We work over WhatsApp and video calls, anywhere in Algeria."),
  ],
  "ct": ("Free quote", "Let's talk about your project", "Describe it in a few lines: we'll come back with questions or a first estimate."),
  "ct_info": [("chat", "WhatsApp: +213 550 31 27 83"), ("mail", "contact@soft4dz.com"), ("pin", "Staoueli, Algiers"), ("clock", "Every day, 9am – 11pm")],
  "f": {"name": "Name", "email": "Email", "phone": "Phone or WhatsApp", "type": "Project type",
        "types": ["Business website", "Online store", "Web application", "Management software", "Other"],
        "budget": "Planned budget", "budgets": ["Not sure yet", "Under 100,000 DZD", "100,000 – 300,000 DZD", "300,000 – 1,000,000 DZD", "Over 1,000,000 DZD"],
        "msg": "Your project", "note": "Your details are only used to answer you."},
  "ft_desc": "Websites, custom software, store and training, in Algiers.",
  "ft_cols": ["Services", "Our spaces", "Contact"],
  "rights": "All rights reserved.",
  "wa_msg": "Hello SOFT4DZ, I'd like a quote for a project.",
},
}

SPACES = [(DOMAIN + "/", "var(--pri)"), ("https://store.soft4dz.com", "var(--safran)"),
          ("https://formation.soft4dz.com", "var(--tq)"), ("https://academie.soft4dz.com", "var(--rouge)")]
PATH = {"fr": "/", "ar": "/ar/", "en": "/en/"}
REL = {"fr": {"fr": "./", "ar": "ar/", "en": "en/"}, "ar": {"fr": "../", "ar": "./", "en": "../en/"}, "en": {"fr": "../", "ar": "../ar/", "en": "./"}}
LBL = {"fr": "FR", "ar": "عربي", "en": "EN"}


def rosace(alts, pre):
    """Rosace khatam : deux anneaux qui tournent, deux carrés tracés au chargement, 16 pastilles."""
    import math
    dots = "".join(
        f'<circle class="dot" style="--i:{i}" cx="{250 + 214 * math.cos(i * math.pi / 8):.1f}" cy="{250 + 214 * math.sin(i * math.pi / 8):.1f}" r="{7 if i % 2 else 5}" fill="{"#e0a030" if i % 2 else "#8edde6"}"/>'
        for i in range(16))
    ring = "".join(f'<rect x="232" y="22" width="36" height="36" transform="rotate({a} 250 250) rotate(45 250 40)" fill="none" stroke="#8edde6" stroke-opacity=".5" stroke-width="1.5"/>' for a in range(0, 360, 30))
    shots = "".join(f'<img src="{pre}assets/img/{f}" alt="{a}"{" class=on" if i == 0 else ""} width="1440" height="900"{"" if i == 0 else " loading=lazy"}>'
                    for i, (f, a) in enumerate(zip(["store.webp", "formation.webp", "suivi-commande.webp", "admin-commandes.webp"], alts)))
    return f'''<svg viewBox="0 0 500 500" aria-hidden="true">
  <g class="ring r1">{ring}</g>
  <g class="ring r2"><circle cx="250" cy="250" r="196" fill="none" stroke="#fff" stroke-opacity=".18" stroke-dasharray="2 10"/></g>
  <rect class="draw" pathLength="1" style="--len:1" x="85" y="85" width="330" height="330" rx="6" fill="rgba(27,163,181,.10)" stroke="#8edde6" stroke-width="2"/>
  <rect class="draw l2" pathLength="1" style="--len:1" x="85" y="85" width="330" height="330" rx="6" transform="rotate(45 250 250)" fill="rgba(27,163,181,.10)" stroke="#f2c46d" stroke-width="2"/>
  <circle class="draw l3" pathLength="1" style="--len:1" cx="250" cy="250" r="226" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/>
  {dots}
</svg>
<div class="shot">{shots}</div>'''


def page(lang):
    L = T[lang]
    pre = "" if lang == "fr" else "../"
    wa = f"https://wa.me/{WA}?text={quote(L['wa_msg'])}"
    canon = DOMAIN + PATH[lang]
    alts = "".join(f'<link rel="alternate" hreflang="{k}" href="{DOMAIN}{v}">' for k, v in PATH.items())
    langs = "".join(f'<a href="{REL[lang][k]}" hreflang="{k}" lang="{k}"' + (' aria-current="page"' if k == lang else '') + f'>{LBL[k]}</a>' for k in PATH)
    spaces = "".join(f'<a href="{u}"' + (' aria-current="page"' if i == 0 else '') + f'><i style="--c:{c}"></i>{n}</a>' for i, ((u, c), n) in enumerate(zip(SPACES, L["spaces"])))
    n = L["nav"]
    ext = [("https://formation.soft4dz.com", n[3]), ("https://academie.soft4dz.com", n[4]), ("https://store.soft4dz.com", n[5])]
    mnav = (f'<a href="#services">{n[0]}</a><a href="#methode">{n[1]}</a><a href="#realisations">{n[2]}</a>'
            + "".join(f'<a href="{u}">{t}<span class="x">↗</span></a>' for u, t in ext)
            + f'<a class="btn btn-act" href="#devis">{L["cta"]}</a>')
    drawer = (f'<a href="#services">{n[0]}</a><a href="#methode">{n[1]}</a><a href="#realisations">{n[2]}</a><a href="#devis">{L["cta"]}</a>'
              f'<small>{L["menu_more"]}</small>' + "".join(f'<a href="{u}">{t} ↗</a>' for u, t in ext))
    facts = "".join(f'<div><b>{b}</b>{s}</div>' for b, s in L["facts"])
    univ = "".join(
        f'<a class="u rv d{i}{" here" if here else ""}" style="--c:{c}" href="{h}"><span class="ic">{ic(k)}</span><h3>{t}</h3><p>{d}</p>'
        f'<span class="go"><span>{g} →</span><small>{dom}</small></span></a>'
        for i, (k, c, t, d, g, h, dom, here) in enumerate(L["univ"]))
    rows = "".join(f'<li data-k="{k}" tabindex="0"{" class=on" if i == 0 else ""}><b>{t}</b><span>{L["quote"]}</span><p>{d}</p></li>' for i, (k, t, d, _) in enumerate(L["svc"]))
    scr = "".join(f'<img data-k="{k}" src="{pre}assets/img/{f}" alt="{t}"{" class=on" if i == 0 else ""} width="1440" height="900" loading="lazy">' for i, (k, t, _, f) in enumerate(L["svc"]))
    steps = '<span class="prog" aria-hidden="true"></span>' + "".join(f'<li{" class=on" if i == 0 else ""}><small>{s}</small><h3>{t}</h3><p>{d}</p></li>' for i, (s, t, d, _) in enumerate(L["met"]))
    mscr = "".join(f'<img src="{pre}assets/img/{f}" alt="{t}"{" class=on" if i == 0 else ""} width="1440" height="900" loading="lazy">' for i, (_, t, _, f) in enumerate(L["met"]))
    why = "".join(f'<div class="wi rv d{i}"><span class="ic">{ic(k)}</span><h3>{t}</h3><p>{d}</p></div>' for i, (k, t, d) in enumerate(L["why"]))

    def case(img, cat, t, d, tags):
        return (f'<article class="case rv"><div class="img"><img src="{pre}assets/img/{img}" alt="{t}" width="1440" height="900" loading="lazy"></div>'
                f'<div class="b"><small>{cat}</small><h3>{t}</h3><p>{d}</p><div class="tags">{"".join(f"<span>{x}</span>" for x in tags)}</div></div></article>')
    c = L["cases"]
    cases = case(*c[0]) + '<div class="col">' + case(*c[1]) + case(*c[2]) + "</div>"
    faq = "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in L["faq"])
    F = L["f"]
    types = "".join(f"<option>{t}</option>" for t in F["types"])
    budgets = "".join(f"<option>{b}</option>" for b in F["budgets"])
    cinfo = "".join(f'<li><span class="ic">{ic(k)}</span>{v}</li>' for k, v in L["ct_info"])
    fsp = "".join(f'<li><a href="{u}"><i style="--c:{cc}"></i>{nm}</a></li>' for (u, cc), nm in zip(SPACES, L["spaces"]))
    fsvc = "".join(f'<li><a href="#services">{t}</a></li>' for _, t, _, _ in L["svc"])
    ld = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": "SOFT4DZ", "url": DOMAIN + "/",
                     "logo": DOMAIN + "/assets/img/logo.png", "image": DOMAIN + "/assets/img/og.jpg", "email": "contact@soft4dz.com",
                     "telephone": "+213550312783", "address": {"@type": "PostalAddress", "addressLocality": "Staoueli", "addressRegion": "Alger", "addressCountry": "DZ"},
                     "openingHours": "Mo-Su 09:00-23:00", "areaServed": "DZ", "knowsLanguage": ["ar", "fr", "en"]}, ensure_ascii=False)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="{lang}" dir="{L['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{L['title']}</title>
<meta name="description" content="{L['desc']}">
<link rel="canonical" href="{canon}">
{alts}<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">
<meta property="og:type" content="website"><meta property="og:site_name" content="SOFT4DZ"><meta property="og:locale" content="{L['og']}">
<meta property="og:title" content="{L['title']}"><meta property="og:description" content="{L['desc']}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#124a86">
<link rel="icon" type="image/png" href="{pre}assets/img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bungee&family=Readex+Pro:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/css/style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script>
<script type="application/ld+json">{faq_ld}</script>
</head>
<body>
<div class="util"><div class="w"><nav aria-label="SOFT4DZ">{spaces}</nav><div class="lang">{langs}</div></div></div>
<header class="hdr"><div class="w">
  <a class="brand" href="{REL[lang][lang]}"><img src="{pre}assets/img/logo.png" alt="" width="31" height="38"><span class="brand-word">SOFT4DZ</span></a>
  <nav class="mnav" aria-label="{L['menu']}">{mnav}</nav>
  <button class="burger" type="button" aria-expanded="false" aria-label="{L['menu']}">☰</button>
</div></header>
<nav class="drawer" aria-label="{L['menu']}"><button class="x" type="button" aria-label="×">×</button>{drawer}</nav>

<main id="top">
<section class="hero" aria-labelledby="h1">
  <div class="zl" aria-hidden="true"></div><div class="dunes" aria-hidden="true"></div>
  <div class="w">
    <div>
      <span class="kick in" style="--d:0">{L['kick']}</span>
      <h1 id="h1" class="in" style="--d:1">{L['h1']}</h1>
      <p class="lead in" style="--d:2">{L['lead']}</p>
      <div class="ctas in" style="--d:3"><a class="btn btn-act" href="#devis">{L['cta']}{ARR}</a><a class="btn btn-gl" href="{wa}" target="_blank" rel="noopener">{ic('chat')}{L['wa']}</a></div>
      <div class="facts in" style="--d:4">{facts}</div>
    </div>
    <div class="rosace">{rosace(L['shots_alt'], pre)}<div class="tag"><i aria-hidden="true"></i><span><b>{L['tag'][0]}</b>{L['tag'][1]}</span></div></div>
  </div>
</section>
<div class="frise" aria-hidden="true"></div>

<section class="sec" id="univers"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['univ_t'][0]}</span><h2>{L['univ_t'][1]}</h2><p>{L['univ_t'][2]}</p></div>
  <div class="univ">{univ}</div>
</div></section>

<section class="sec svc-bg" id="services"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['svc_t'][0]}</span><h2>{L['svc_t'][1]}</h2><p>{L['svc_t'][2]}</p></div>
  <div class="svc"><ul class="rows rv">{rows}</ul><div class="screen rv d1"><div class="bar" aria-hidden="true"><i></i><i></i><i></i></div>{scr}</div></div>
</div></section>

<section class="sec" id="methode"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['met_t'][0]}</span><h2>{L['met_t'][1]}</h2><p>{L['met_t'][2]}</p></div>
  <div class="method"><ol class="steps">{steps}</ol><div class="screen rv d1"><div class="bar" aria-hidden="true"><i></i><i></i><i></i></div>{mscr}</div></div>
</div></section>

<section class="sec band"><div class="w">
  <div class="sh rv"><span class="eyebrow" style="color:var(--menthe)">{L['why_t'][0]}</span><h2>{L['why_t'][1]}</h2><p>{L['why_t'][2]}</p></div>
  <div class="why">{why}</div>
</div></section>
<div class="frise" aria-hidden="true"></div>

<section class="sec" id="realisations"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['cases_t'][0]}</span><h2>{L['cases_t'][1]}</h2></div>
  <div class="cases">{cases}</div>
</div></section>

<section class="sec" id="questions" style="padding-top:0"><div class="w">
  <div class="sh c rv"><span class="eyebrow">{L['faq_t'][0]}</span><h2>{L['faq_t'][1]}</h2></div>
  <div class="faq">{faq}</div>
</div></section>

<section class="sec" id="devis" style="padding-top:0"><div class="w"><div class="contact rv">
  <div><div class="sh" style="margin-bottom:0"><span class="eyebrow">{L['ct'][0]}</span><h2>{L['ct'][1]}</h2><p>{L['ct'][2]}</p></div><ul class="cl">{cinfo}</ul></div>
  <form class="dv" action="/contact.php" method="post">
    <input type="hidden" name="lang" value="{lang}">
    <label>{F['name']}<input name="name" required autocomplete="name"></label>
    <label>{F['email']}<input name="email" type="email" required autocomplete="email" dir="ltr"></label>
    <label>{F['phone']}<input name="phone" type="tel" autocomplete="tel" dir="ltr"></label>
    <label>{F['type']}<select name="type">{types}</select></label>
    <label class="full">{F['budget']}<select name="budget">{budgets}</select></label>
    <label class="full">{F['msg']}<textarea name="message" required></textarea></label>
    <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
    <div class="full"><button class="btn btn-act" type="submit" style="width:100%">{L['cta']}{ARR}</button>
      <p class="fnote" data-status role="status" hidden style="margin-top:10px;font-weight:600"></p>
      <p class="fnote" style="margin-top:8px">{F['note']}</p></div>
  </form>
</div></div></section>
</main>

<footer class="ftr"><div class="w">
  <div class="fg">
    <div><a class="brand" href="{REL[lang][lang]}"><img src="{pre}assets/img/logo.png" alt="" width="31" height="38"><span class="brand-word">SOFT4DZ</span></a><p>{L['ft_desc']}</p></div>
    <div><h4>{L['ft_cols'][0]}</h4><ul>{fsvc}</ul></div>
    <div class="sp"><h4>{L['ft_cols'][1]}</h4><ul>{fsp}</ul></div>
    <div><h4>{L['ft_cols'][2]}</h4><ul>{"".join(f"<li>{v}</li>" for _, v in L['ct_info'][:3])}</ul></div>
  </div>
  <div class="cp"><span>© 2026 SOFT4DZ. {L['rights']}</span><span class="lang" style="gap:10px">{langs}</span></div>
</div></footer>

<div class="mbar"><a class="btn btn-line" href="{wa}" target="_blank" rel="noopener">{ic('chat')}WhatsApp</a><a class="btn btn-act" href="#devis">{L['cta']}</a></div>
<script src="{pre}assets/js/main.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    for lang in T:
        out = ROOT / ("index.html" if lang == "fr" else f"{lang}/index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
        print("ok", out.relative_to(ROOT))
