"""Génère index.html (FR), ar/index.html et en/index.html à partir des textes ci-dessous.

Usage : python3 build.py
Les éléments marqués [ ... ] sont à remplir par SOFT4DZ (aucun chiffre ni témoignage inventé).
"""
from pathlib import Path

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
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
}
def ic(name, cls=""):
    return f'<svg {cls} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'

T = {
"fr": {
  "dir": "ltr", "og": "fr_DZ",
  "title": "SOFT4DZ — Création de sites web et logiciels sur mesure en Algérie",
  "desc": "SOFT4DZ conçoit des sites web, applications et logiciels sur mesure pour les entreprises algériennes : paiement CIB et Edahabia, versions français, arabe et anglais, maintenance incluse.",
  "spaces": ["Agence", "Boutique", "Formation", "Académie"],
  "nav": ["Services", "Logiciels", "Réalisations", "Formation", "Académie", "Boutique"], "cta": "Demander un devis",
  "menu_more": "Nos autres espaces",
  "stages": [
    ("h1", "Agence digitale · Alger", 'Des sites et des logiciels qui <span class="grad">font tourner</span> votre activité.',
     "Nous concevons, développons et maintenons des sites web, des applications et des logiciels de gestion pour les entreprises algériennes."),
    ("h2", "Sur mesure", 'Pensé pour <span class="grad">l\'Algérie</span>, dès la première ligne de code.',
     "Paiement CIB et Edahabia, interfaces en arabe, en français et en anglais, hébergement et support local."),
    ("h2", "Votre projet", 'Du premier appel à la <span class="grad">mise en ligne</span>.',
     "Un devis clair sous 48 h, une maquette validée avant de coder, puis un suivi après le lancement."),
  ],
  "hero_ctas": ["Demander un devis gratuit", "Écrire sur WhatsApp"], "scroll": "Faites défiler",
  "proof": [("CIB · Edahabia", "paiement en ligne intégré"), ("FR · عربي · EN", "sites trilingues, arabe RTL"),
            ("7j/7 · 9h–23h", "support WhatsApp"), ("Votre code", "le projet vous appartient")],
  "univ_t": ("Nos univers", "Un seul partenaire pour tout votre digital", "Développement, logiciels, boutique, formation : un compte SOFT4DZ unique pour nos quatre espaces."),
  "univ": [
    ("code", "var(--blue)", "Développement", "Sites web, applications et logiciels sur mesure pour votre entreprise.", "Demander un devis", "#contact", "soft4dz.com", True),
    ("cart", "var(--or)", "Boutique", "Licences Windows et Office, antivirus, abonnements : livraison rapide.", "Visiter la boutique", "https://store.soft4dz.com", "store.soft4dz.com", False),
    ("cap", "var(--teal)", "Formation", "Sessions en présentiel à Alger pour particuliers et équipes.", "Voir les sessions", "https://formation.soft4dz.com", "formation.soft4dz.com", False),
    ("play", "var(--violet)", "Académie", "Cours en ligne et certificats, à votre rythme, partout en Algérie.", "Découvrir les cours", "https://academie.soft4dz.com", "academie.soft4dz.com", False),
  ],
  "svc_t": ("Services", "Ce que nous construisons pour vous", "Chaque projet part de votre objectif : vendre plus, gagner du temps ou mieux piloter votre activité."),
  "svc": [
    ("Site vitrine", "Soyez trouvé sur Google et inspirez confiance dès la première visite.", ["Design sur mesure, mobile d'abord", "Référencement Google de base", "Français, arabe, anglais"], "À partir de <b class=\"fill\">[prix] DA</b>"),
    ("Site e-commerce", "Vendez en ligne 24 h/24 et encaissez directement en dinars.", ["Paiement CIB, Edahabia, CCP", "Gestion des commandes et du stock", "Livraison et suivi client"], "À partir de <b class=\"fill\">[prix] DA</b>"),
    ("Application web", "Mettez vos processus en ligne : portails clients, réservations, plateformes.", ["Espaces clients sécurisés", "Tableaux de bord", "Connexion à vos outils"], "Sur devis"),
    ("Application mobile", "Restez dans la poche de vos clients sur Android et iOS.", ["Notifications", "Paiement intégré", "Publication sur les stores"], "Sur devis"),
    ("Logiciel de gestion", "Remplacez les fichiers Excel par un outil fait pour votre organisation.", ["Stock, facturation, RH", "Multi-sites et multi-utilisateurs", "Rapports et exports"], "Sur devis"),
    ("Maintenance et hébergement", "Dormez tranquille : votre site reste rapide, à jour et sauvegardé.", ["Sauvegardes et mises à jour", "Surveillance et sécurité", "Support WhatsApp"], "Forfait mensuel"),
  ],
  "soft_t": ("Nos logiciels", "Des logiciels prêts à l'emploi", "Développés par SOFT4DZ, installés chez vous et pris en main en quelques jours."),
  "soft": [("Gestion", "var(--teal)"), ("Commerce", "var(--or)"), ("Services", "var(--violet)")],
  "soft_name": "[Nom du logiciel]", "soft_desc": "[À qui il sert et quel problème il résout, en une phrase.]",
  "soft_btn": ["Demander une démo", "Tarifs"],
  "why_t": ("Pourquoi SOFT4DZ", "Une agence qui connaît le terrain algérien"),
  "why_tag": ("Paiement en ligne local", "Nous intégrons déjà CIB et Edahabia sur notre propre boutique."),
  "why": [
    ("card", "Le paiement algérien maîtrisé", "CIB, Edahabia et CCP : nous intégrons les solutions locales et nous les utilisons nous-mêmes au quotidien."),
    ("globe", "Arabe, français, anglais", "Des sites réellement trilingues, avec une mise en page arabe de droite à gauche soignée, pas une simple traduction."),
    ("key", "Vous restez propriétaire", "Code source, nom de domaine et données vous appartiennent. Pas d'abonnement captif."),
    ("shield", "Un suivi après la livraison", "Hébergement, sauvegardes, mises à jour et support WhatsApp 7j/7 de 9 h à 23 h."),
  ],
  "steps_t": ("Méthode", "Comment se déroule votre projet"),
  "steps": [("Échange", "Un appel ou un message pour comprendre votre besoin et votre budget.", "Jour 1"),
            ("Devis et maquette", "Un devis clair, puis une maquette que vous validez avant tout développement.", "Sous 48 h"),
            ("Développement", "Des livraisons régulières : vous voyez le projet avancer.", "Selon le projet"),
            ("Lancement et suivi", "Mise en ligne, formation de votre équipe, maintenance et support.", "En continu")],
  "cases_t": ("Réalisations", "Nos propres plateformes, en production"),
  "cases": [
    ("case-store", "E-commerce · Paiement en ligne", "SOFT4DZ Store", "Boutique de licences et d'abonnements : paiement CIB et Edahabia, livraison automatique, suivi de commande en temps réel, trois langues.", ["PHP", "CIB / Edahabia", "FR · AR · EN"]),
    ("case-formation", "Site événementiel", "SOFT4DZ Formation", "Site d'inscription aux formations en présentiel à Alger : programme, sessions et inscriptions en ligne.", ["Inscriptions", "Responsive"]),
  ],
  "case_more": ("Projet client", "[Nom du client]", "[Décrivez ici un projet réalisé pour un client, avec son accord.]"),
  "quotes_t": ("Témoignages", "Ce que disent nos clients"),
  "quote": ("[Témoignage réel d'un client, avec son accord.]", "[Nom, fonction, entreprise]"),
  "faq_t": ("Questions fréquentes", "Vous vous posez sûrement ces questions"),
  "faq": [
    ("Combien coûte un site web ?", "Cela dépend du type de site et des fonctions. Un site vitrine et une boutique en ligne ont des prix « à partir de » affichés ci-dessus ; pour une application ou un logiciel, nous établissons un devis gratuit sous 48 h."),
    ("Combien de temps faut-il pour créer mon site ?", "Comptez généralement quelques semaines pour un site vitrine et davantage pour un e-commerce ou un logiciel. Le planning précis figure dans le devis."),
    ("Pouvez-vous intégrer le paiement CIB et Edahabia ?", "Oui. Nous intégrons le paiement en ligne par carte CIB et Edahabia, ainsi que le paiement par CCP ou à la livraison."),
    ("Mon site sera-t-il en arabe ?", "Oui, si vous le souhaitez : nous livrons des sites en français, en arabe (mise en page de droite à gauche) et en anglais."),
    ("Qui est propriétaire du site ?", "Vous. Le code, le nom de domaine et les données vous appartiennent à la fin du projet."),
    ("Proposez-vous l'hébergement et la maintenance ?", "Oui, avec un forfait mensuel : hébergement, sauvegardes, mises à jour, sécurité et support WhatsApp."),
  ],
  "ct": ("Parlons de votre projet", "Un projet en tête ?", "Décrivez-le en quelques lignes : nous revenons vers vous sous 24 h avec des questions ou un premier chiffrage."),
  "ct_info": ["WhatsApp : 0550 31 27 83", "contact@soft4dz.com", "Staoueli, Alger", "Tous les jours, 9 h – 23 h"],
  "f": {"type": "Type de projet", "types": ["Site vitrine", "E-commerce", "Application", "Logiciel", "Autre"],
        "name": "Nom et prénom", "company": "Entreprise", "phone": "Téléphone / WhatsApp", "email": "E-mail",
        "budget": "Budget estimé", "budgets": ["Je ne sais pas encore", "Moins de 100 000 DA", "100 000 – 300 000 DA", "300 000 – 1 000 000 DA", "Plus de 1 000 000 DA"],
        "msg": "Votre projet", "send": "Envoyer ma demande", "note": "Réponse sous 24 h. Vos informations servent uniquement à vous répondre."},
  "ft_desc": "Agence digitale à Alger : sites web, logiciels sur mesure, boutique et formation.",
  "ft_cols": ["Services", "Nos espaces", "Contact"],
  "ft_svc": ["Site vitrine", "E-commerce", "Applications", "Logiciels"],
  "ft_legal": ["Mentions légales", "Confidentialité"], "rights": "Tous droits réservés.",
  "mbar": ["WhatsApp", "Demander un devis"],
  "wa_msg": "Bonjour SOFT4DZ, je souhaite un devis pour un projet.",
},
"ar": {
  "dir": "rtl", "og": "ar_DZ",
  "title": "SOFT4DZ — تصميم مواقع الويب والبرمجيات حسب الطلب في الجزائر",
  "desc": "تصمّم SOFT4DZ مواقع الويب والتطبيقات والبرمجيات حسب الطلب للمؤسسات الجزائرية: دفع عبر CIB والذهبية، نسخ بالعربية والفرنسية والإنجليزية، مع الصيانة.",
  "spaces": ["الوكالة", "المتجر", "التكوين", "الأكاديمية"],
  "nav": ["الخدمات", "البرمجيات", "أعمالنا", "التكوين", "الأكاديمية", "المتجر"], "cta": "اطلب عرض سعر",
  "menu_more": "فضاءاتنا الأخرى",
  "stages": [
    ("h1", "وكالة رقمية · الجزائر العاصمة", 'مواقع وبرمجيات <span class="grad">تُشغّل</span> نشاطك.',
     "نصمّم ونطوّر ونصون مواقع الويب والتطبيقات وبرمجيات التسيير للمؤسسات الجزائرية."),
    ("h2", "حسب الطلب", 'مصمَّم <span class="grad">للجزائر</span> من أول سطر برمجي.',
     "دفع عبر CIB والذهبية، واجهات بالعربية والفرنسية والإنجليزية، استضافة ودعم محلي."),
    ("h2", "مشروعك", 'من أول اتصال إلى <span class="grad">الإطلاق</span>.',
     "عرض سعر واضح خلال 48 ساعة، ونموذج تصميم تصادق عليه قبل البرمجة، ثم متابعة بعد الإطلاق."),
  ],
  "hero_ctas": ["اطلب عرض سعر مجاني", "راسلنا على واتساب"], "scroll": "مرّر للأسفل",
  "proof": [("CIB · الذهبية", "دفع إلكتروني مدمج"), ("عربي · FR · EN", "مواقع بثلاث لغات"),
            ("7/7 · 9س–23س", "دعم عبر واتساب"), ("الكود ملكك", "المشروع ملك لك")],
  "univ_t": ("فضاءاتنا", "شريك واحد لكل احتياجاتك الرقمية", "تطوير، برمجيات، متجر، تكوين: حساب SOFT4DZ واحد لفضاءاتنا الأربعة."),
  "univ": [
    ("code", "var(--blue)", "التطوير", "مواقع ويب وتطبيقات وبرمجيات حسب الطلب لمؤسستك.", "اطلب عرض سعر", "#contact", "soft4dz.com", True),
    ("cart", "var(--or)", "المتجر", "تراخيص Windows وOffice، مضادات الفيروسات، اشتراكات: تسليم سريع.", "زر المتجر", "https://store.soft4dz.com/ar", "store.soft4dz.com", False),
    ("cap", "var(--teal)", "التكوين", "دورات حضورية في الجزائر العاصمة للأفراد والفرق.", "اطّلع على الدورات", "https://formation.soft4dz.com", "formation.soft4dz.com", False),
    ("play", "var(--violet)", "الأكاديمية", "دروس عبر الإنترنت وشهادات، بالوتيرة التي تناسبك.", "اكتشف الدروس", "https://academie.soft4dz.com", "academie.soft4dz.com", False),
  ],
  "svc_t": ("الخدمات", "ما نبنيه لك", "كل مشروع ينطلق من هدفك: بيع أكثر، توفير الوقت أو تسيير أفضل لنشاطك."),
  "svc": [
    ("موقع تعريفي", "كن حاضرًا على Google واكسب ثقة زوارك من أول زيارة.", ["تصميم خاص، مناسب للهاتف أولًا", "تهيئة أساسية لمحركات البحث", "عربي، فرنسي، إنجليزي"], "ابتداءً من <b class=\"fill\">[السعر] دج</b>"),
    ("متجر إلكتروني", "بِع عبر الإنترنت على مدار الساعة واستلم مدفوعاتك بالدينار.", ["دفع CIB والذهبية وCCP", "تسيير الطلبات والمخزون", "التوصيل ومتابعة الزبائن"], "ابتداءً من <b class=\"fill\">[السعر] دج</b>"),
    ("تطبيق ويب", "انقل عملياتك إلى الإنترنت: فضاءات زبائن، حجوزات، منصات.", ["فضاءات زبائن آمنة", "لوحات قيادة", "ربط بأدواتك"], "حسب عرض السعر"),
    ("تطبيق هاتف", "كن في جيب زبائنك على Android وiOS.", ["إشعارات", "دفع مدمج", "النشر على المتاجر"], "حسب عرض السعر"),
    ("برنامج تسيير", "استبدل ملفات Excel بأداة مصممة لمؤسستك.", ["المخزون، الفوترة، الموارد البشرية", "عدة فروع وعدة مستخدمين", "تقارير وتصدير"], "حسب عرض السعر"),
    ("الصيانة والاستضافة", "اطمئن: يبقى موقعك سريعًا ومحدّثًا ومحفوظًا.", ["نسخ احتياطية وتحديثات", "مراقبة وحماية", "دعم عبر واتساب"], "اشتراك شهري"),
  ],
  "soft_t": ("برمجياتنا", "برمجيات جاهزة للاستعمال", "طوّرتها SOFT4DZ، تُثبَّت لديك وتتحكم فيها خلال أيام."),
  "soft": [("تسيير", "var(--teal)"), ("تجارة", "var(--or)"), ("خدمات", "var(--violet)")],
  "soft_name": "[اسم البرنامج]", "soft_desc": "[لمن يُوجَّه وأي مشكلة يحل، في جملة واحدة.]",
  "soft_btn": ["اطلب عرضًا تجريبيًا", "الأسعار"],
  "why_t": ("لماذا SOFT4DZ", "وكالة تعرف الواقع الجزائري"),
  "why_tag": ("دفع إلكتروني محلي", "ندمج CIB والذهبية في متجرنا الخاص."),
  "why": [
    ("card", "نتقن الدفع الجزائري", "CIB والذهبية وCCP: ندمج الحلول المحلية ونستعملها يوميًا بأنفسنا."),
    ("globe", "عربي، فرنسي، إنجليزي", "مواقع بثلاث لغات فعلًا، مع تصميم عربي من اليمين إلى اليسار متقن، وليس مجرد ترجمة."),
    ("key", "تبقى المالك", "الكود المصدري واسم النطاق والبيانات ملك لك، دون اشتراك يقيّدك."),
    ("shield", "متابعة بعد التسليم", "استضافة، نسخ احتياطية، تحديثات ودعم عبر واتساب 7/7 من 9 صباحًا إلى 11 ليلًا."),
  ],
  "steps_t": ("المنهجية", "كيف يسير مشروعك"),
  "steps": [("التواصل", "اتصال أو رسالة لفهم احتياجك وميزانيتك.", "اليوم الأول"),
            ("عرض السعر والنموذج", "عرض سعر واضح، ثم نموذج تصميم تصادق عليه قبل أي تطوير.", "خلال 48 ساعة"),
            ("التطوير", "تسليمات منتظمة: ترى مشروعك يتقدم.", "حسب المشروع"),
            ("الإطلاق والمتابعة", "النشر، تكوين فريقك، الصيانة والدعم.", "بشكل مستمر")],
  "cases_t": ("أعمالنا", "منصاتنا الخاصة، قيد التشغيل"),
  "cases": [
    ("case-store", "تجارة إلكترونية · دفع عبر الإنترنت", "متجر SOFT4DZ", "متجر للتراخيص والاشتراكات: دفع CIB والذهبية، تسليم آلي، تتبع الطلبات لحظيًا، ثلاث لغات.", ["PHP", "CIB / الذهبية", "عربي · FR · EN"]),
    ("case-formation", "موقع فعاليات", "تكوين SOFT4DZ", "موقع للتسجيل في الدورات الحضورية بالجزائر العاصمة: البرنامج، المواعيد والتسجيل عبر الإنترنت.", ["تسجيلات", "متجاوب"]),
  ],
  "case_more": ("مشروع زبون", "[اسم الزبون]", "[صف هنا مشروعًا أنجزته لزبون، بموافقته.]"),
  "quotes_t": ("آراء الزبائن", "ماذا يقول زبائننا"),
  "quote": ("[شهادة حقيقية لزبون، بموافقته.]", "[الاسم، الوظيفة، المؤسسة]"),
  "faq_t": ("الأسئلة الشائعة", "أسئلة تطرحها بالتأكيد"),
  "faq": [
    ("كم يكلف موقع الويب؟", "يعتمد ذلك على نوع الموقع ووظائفه. للموقع التعريفي والمتجر الإلكتروني أسعار «ابتداءً من» معروضة أعلاه؛ أما التطبيقات والبرمجيات فنقدّم عرض سعر مجاني خلال 48 ساعة."),
    ("كم من الوقت يستغرق إنجاز موقعي؟", "عادةً بضعة أسابيع للموقع التعريفي، وأكثر للمتجر الإلكتروني أو البرنامج. الجدول الزمني الدقيق يُذكر في عرض السعر."),
    ("هل يمكنكم دمج الدفع عبر CIB والذهبية؟", "نعم. ندمج الدفع الإلكتروني ببطاقة CIB والذهبية، إضافة إلى الدفع عبر CCP أو عند الاستلام."),
    ("هل سيكون موقعي بالعربية؟", "نعم إن رغبت: نسلّم مواقع بالعربية (من اليمين إلى اليسار) والفرنسية والإنجليزية."),
    ("من يملك الموقع؟", "أنت. الكود واسم النطاق والبيانات ملك لك عند نهاية المشروع."),
    ("هل تقدمون الاستضافة والصيانة؟", "نعم، باشتراك شهري: استضافة، نسخ احتياطية، تحديثات، حماية ودعم عبر واتساب."),
  ],
  "ct": ("لنتحدث عن مشروعك", "لديك مشروع؟", "صفه في بضعة أسطر: نعود إليك خلال 24 ساعة بأسئلة أو بتقدير أولي."),
  "ct_info": ["واتساب: 0550 31 27 83", "contact@soft4dz.com", "اسطاوالي، الجزائر العاصمة", "كل يوم، 9 صباحًا – 11 ليلًا"],
  "f": {"type": "نوع المشروع", "types": ["موقع تعريفي", "متجر إلكتروني", "تطبيق", "برنامج", "آخر"],
        "name": "الاسم واللقب", "company": "المؤسسة", "phone": "الهاتف / واتساب", "email": "البريد الإلكتروني",
        "budget": "الميزانية التقديرية", "budgets": ["لا أعرف بعد", "أقل من 100 000 دج", "100 000 – 300 000 دج", "300 000 – 1 000 000 دج", "أكثر من 1 000 000 دج"],
        "msg": "مشروعك", "send": "أرسل طلبي", "note": "رد خلال 24 ساعة. تُستعمل معلوماتك للرد عليك فقط."},
  "ft_desc": "وكالة رقمية في الجزائر العاصمة: مواقع ويب، برمجيات حسب الطلب، متجر وتكوين.",
  "ft_cols": ["الخدمات", "فضاءاتنا", "اتصل بنا"],
  "ft_svc": ["موقع تعريفي", "متجر إلكتروني", "تطبيقات", "برمجيات"],
  "ft_legal": ["الإشعارات القانونية", "الخصوصية"], "rights": "جميع الحقوق محفوظة.",
  "mbar": ["واتساب", "اطلب عرض سعر"],
  "wa_msg": "مرحبًا SOFT4DZ، أريد عرض سعر لمشروع.",
},
"en": {
  "dir": "ltr", "og": "en_US",
  "title": "SOFT4DZ — Custom websites and software in Algeria",
  "desc": "SOFT4DZ builds custom websites, apps and business software for Algerian companies: CIB and Edahabia payments, French, Arabic and English versions, maintenance included.",
  "spaces": ["Agency", "Store", "Training", "Academy"],
  "nav": ["Services", "Software", "Work", "Training", "Academy", "Store"], "cta": "Get a quote",
  "menu_more": "Our other spaces",
  "stages": [
    ("h1", "Digital agency · Algiers", 'Websites and software that <span class="grad">run</span> your business.',
     "We design, build and maintain websites, apps and business software for Algerian companies."),
    ("h2", "Custom-built", 'Designed for <span class="grad">Algeria</span> from the first line of code.',
     "CIB and Edahabia payments, Arabic, French and English interfaces, local hosting and support."),
    ("h2", "Your project", 'From first call to <span class="grad">launch</span>.',
     "A clear quote within 48 hours, a mockup you approve before coding, and support after launch."),
  ],
  "hero_ctas": ["Get a free quote", "Message us on WhatsApp"], "scroll": "Scroll",
  "proof": [("CIB · Edahabia", "built-in online payment"), ("FR · عربي · EN", "trilingual sites, RTL Arabic"),
            ("7/7 · 9am–11pm", "WhatsApp support"), ("Your code", "you own the project")],
  "univ_t": ("Our spaces", "One partner for all things digital", "Development, software, store, training: one SOFT4DZ account across our four spaces."),
  "univ": [
    ("code", "var(--blue)", "Development", "Custom websites, apps and software for your business.", "Get a quote", "#contact", "soft4dz.com", True),
    ("cart", "var(--or)", "Store", "Windows and Office licences, antivirus, subscriptions: fast delivery.", "Visit the store", "https://store.soft4dz.com/en", "store.soft4dz.com", False),
    ("cap", "var(--teal)", "Training", "In-person sessions in Algiers for individuals and teams.", "See sessions", "https://formation.soft4dz.com", "formation.soft4dz.com", False),
    ("play", "var(--violet)", "Academy", "Online courses and certificates, at your own pace.", "Browse courses", "https://academie.soft4dz.com", "academie.soft4dz.com", False),
  ],
  "svc_t": ("Services", "What we build for you", "Every project starts from your goal: sell more, save time or run your business better."),
  "svc": [
    ("Business website", "Get found on Google and earn trust from the first visit.", ["Custom, mobile-first design", "Core SEO setup", "French, Arabic, English"], "From <b class=\"fill\">[price] DZD</b>"),
    ("E-commerce store", "Sell online around the clock and get paid in dinars.", ["CIB, Edahabia, CCP payments", "Orders and stock management", "Delivery and customer tracking"], "From <b class=\"fill\">[price] DZD</b>"),
    ("Web application", "Move your processes online: client portals, bookings, platforms.", ["Secure client areas", "Dashboards", "Connected to your tools"], "Quote-based"),
    ("Mobile app", "Stay in your customers' pockets on Android and iOS.", ["Notifications", "Built-in payment", "Store publishing"], "Quote-based"),
    ("Business software", "Replace spreadsheets with a tool built for how you work.", ["Stock, invoicing, HR", "Multi-site, multi-user", "Reports and exports"], "Quote-based"),
    ("Maintenance and hosting", "Rest easy: your site stays fast, updated and backed up.", ["Backups and updates", "Monitoring and security", "WhatsApp support"], "Monthly plan"),
  ],
  "soft_t": ("Our software", "Ready-to-use software", "Built by SOFT4DZ, installed for you and up and running in days."),
  "soft": [("Management", "var(--teal)"), ("Retail", "var(--or)"), ("Services", "var(--violet)")],
  "soft_name": "[Software name]", "soft_desc": "[Who it's for and what problem it solves, in one sentence.]",
  "soft_btn": ["Request a demo", "Pricing"],
  "why_t": ("Why SOFT4DZ", "An agency that knows the Algerian market"),
  "why_tag": ("Local online payment", "We already run CIB and Edahabia on our own store."),
  "why": [
    ("card", "Algerian payments, mastered", "CIB, Edahabia and CCP: we integrate local solutions and use them ourselves every day."),
    ("globe", "Arabic, French, English", "Truly trilingual sites, with carefully crafted right-to-left Arabic layouts, not just translations."),
    ("key", "You stay the owner", "Source code, domain name and data are yours. No lock-in subscription."),
    ("shield", "Support after delivery", "Hosting, backups, updates and WhatsApp support 7 days a week, 9am to 11pm."),
  ],
  "steps_t": ("Process", "How your project unfolds"),
  "steps": [("Discovery", "A call or message to understand your needs and budget.", "Day 1"),
            ("Quote and mockup", "A clear quote, then a mockup you approve before any development.", "Within 48h"),
            ("Development", "Regular deliveries: you see your project take shape.", "Per project"),
            ("Launch and support", "Go-live, team training, maintenance and support.", "Ongoing")],
  "cases_t": ("Work", "Our own platforms, live in production"),
  "cases": [
    ("case-store", "E-commerce · Online payment", "SOFT4DZ Store", "Licence and subscription store: CIB and Edahabia payments, automatic delivery, real-time order tracking, three languages.", ["PHP", "CIB / Edahabia", "FR · AR · EN"]),
    ("case-formation", "Event website", "SOFT4DZ Training", "Registration site for in-person training in Algiers: programme, sessions and online sign-up.", ["Registrations", "Responsive"]),
  ],
  "case_more": ("Client project", "[Client name]", "[Describe a project delivered for a client, with their consent.]"),
  "quotes_t": ("Testimonials", "What our clients say"),
  "quote": ("[A real client testimonial, with their consent.]", "[Name, role, company]"),
  "faq_t": ("FAQ", "Questions you're probably asking"),
  "faq": [
    ("How much does a website cost?", "It depends on the type of site and its features. Business sites and online stores have \"from\" prices shown above; for apps and software we send a free quote within 48 hours."),
    ("How long does it take?", "Usually a few weeks for a business site, longer for an online store or software. The exact schedule is in the quote."),
    ("Can you integrate CIB and Edahabia payments?", "Yes. We integrate online card payments with CIB and Edahabia, as well as CCP and cash on delivery."),
    ("Will my site be in Arabic?", "Yes, if you wish: we deliver sites in French, Arabic (right-to-left) and English."),
    ("Who owns the website?", "You do. Code, domain name and data are yours at the end of the project."),
    ("Do you offer hosting and maintenance?", "Yes, as a monthly plan: hosting, backups, updates, security and WhatsApp support."),
  ],
  "ct": ("Let's talk about your project", "Have a project in mind?", "Describe it in a few lines: we'll get back to you within 24 hours with questions or a first estimate."),
  "ct_info": ["WhatsApp: +213 550 31 27 83", "contact@soft4dz.com", "Staoueli, Algiers", "Every day, 9am – 11pm"],
  "f": {"type": "Project type", "types": ["Business site", "E-commerce", "App", "Software", "Other"],
        "name": "Full name", "company": "Company", "phone": "Phone / WhatsApp", "email": "Email",
        "budget": "Estimated budget", "budgets": ["Not sure yet", "Under 100,000 DZD", "100,000 – 300,000 DZD", "300,000 – 1,000,000 DZD", "Over 1,000,000 DZD"],
        "msg": "Your project", "send": "Send my request", "note": "Reply within 24 hours. Your details are only used to answer you."},
  "ft_desc": "Digital agency in Algiers: websites, custom software, store and training.",
  "ft_cols": ["Services", "Our spaces", "Contact"],
  "ft_svc": ["Business sites", "E-commerce", "Apps", "Software"],
  "ft_legal": ["Legal notice", "Privacy"], "rights": "All rights reserved.",
  "mbar": ["WhatsApp", "Get a quote"],
  "wa_msg": "Hello SOFT4DZ, I'd like a quote for a project.",
},
}

SPACE_URLS = [(DOMAIN, "var(--blue)"), ("https://store.soft4dz.com", "var(--or)"),
              ("https://formation.soft4dz.com", "var(--teal)"), ("https://academie.soft4dz.com", "var(--violet)")]
LANG_PATH = {"fr": "/", "ar": "/ar/", "en": "/en/"}

def page(lang):
    L = T[lang]
    pre = "" if lang == "fr" else "../"
    from urllib.parse import quote
    wa = f"https://wa.me/{WA}?text={quote(L['wa_msg'])}"
    canon = DOMAIN + LANG_PATH[lang]
    alts = "".join(f'<link rel="alternate" hreflang="{k}" href="{DOMAIN}{v}">' for k, v in LANG_PATH.items())
    REL = {"fr": {"fr": "./", "ar": "ar/", "en": "en/"}, "ar": {"fr": "../", "ar": "./", "en": "../en/"}, "en": {"fr": "../", "ar": "../ar/", "en": "./"}}
    LBL = {"fr": "FR", "ar": "عربي", "en": "EN"}
    langs = "".join(f'<a href="{REL[lang][k]}" hreflang="{k}"' + (' aria-current="page"' if k == lang else '') + f'>{LBL[k]}</a>' for k in LANG_PATH)
    spaces = "".join(f'<a href="{u}"{" aria-current=page" if i == 0 else ""}><i style="--c:{c}"></i>{n}</a>' for i, ((u, c), n) in enumerate(zip(SPACE_URLS, L["spaces"])))
    n = L["nav"]
    nav_ext = [("https://formation.soft4dz.com", n[3]), ("https://academie.soft4dz.com", n[4]), ("https://store.soft4dz.com", n[5])]
    mnav = (f'<a href="#services">{n[0]}</a><a href="#logiciels">{n[1]}</a><a href="#realisations">{n[2]}</a>'
            + "".join(f'<a href="{u}">{t}<span class="x">↗</span></a>' for u, t in nav_ext)
            + f'<a class="btn btn-or" href="#contact">{L["cta"]}</a>')
    drawer = (f'<a href="#services">{n[0]}</a><a href="#logiciels">{n[1]}</a><a href="#realisations">{n[2]}</a><a href="#contact">{L["cta"]}</a>'
              f'<small>{L["menu_more"]}</small>' + "".join(f'<a href="{u}">{t} ↗</a>' for u, t in nav_ext))
    stages = "".join(
        f'<div class="stage"><span class="eyebrow">{eb}</span><{tag}>{h}</{tag}><p>{p}</p>'
        f'<div class="ctas"><a class="btn btn-or" href="#contact">{L["hero_ctas"][0]}</a>'
        f'<a class="btn btn-gl" href="{wa}" target="_blank" rel="noopener">{ic("chat")}{L["hero_ctas"][1]}</a></div></div>'
        for tag, eb, h, p in L["stages"])
    proof = "".join(f'<div class="rv d{i}"><b>{b}</b><span>{s}</span></div>' for i, (b, s) in enumerate(L["proof"]))
    univ = "".join(
        f'<a class="u rv d{i}{" here" if here else ""}" style="--c:{c}" href="{href}"><div class="ic">{ic(icn)}</div><h3>{t}</h3><p>{d}</p>'
        f'<div class="go"><span>{go} <span class="arr">→</span></span><small>{dom}</small></div></a>'
        for i, (icn, c, t, d, go, href, dom, here) in enumerate(L["univ"]))
    svc = "".join(
        f'<div class="s rv d{i % 3}"><span class="n">0{i + 1}</span><h3>{t}</h3><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul><div class="pr">{pr}</div></div>'
        for i, (t, d, li, pr) in enumerate(L["svc"]))
    softs = "".join(
        f'<div class="sw rv d{i}" style="--c:{c}"><div class="shot"><div class="ui"><div class="side"><i></i><i></i><i></i><i></i><i></i></div>'
        f'<div class="main"><div class="k"><i></i><i></i><i></i></div><i class="ch"></i></div></div></div>'
        f'<div class="b"><span class="chip">{tg}</span><h3 class="fill">{L["soft_name"]}</h3><p class="fill">{L["soft_desc"]}</p>'
        f'<div class="acts"><a class="btn btn-or" href="{wa}" target="_blank" rel="noopener">{L["soft_btn"][0]}</a><a class="btn btn-gl" href="#contact">{L["soft_btn"][1]}</a></div></div></div>'
        for i, (tg, c) in enumerate(L["soft"]))
    why = "".join(f'<div class="wi rv d{i}"><div class="ic">{ic(icn)}</div><div><h3>{t}</h3><p>{d}</p></div></div>' for i, (icn, t, d) in enumerate(L["why"]))
    steps = "".join(f'<div class="st rv d{i}"><div class="num">0{i + 1}</div><h3>{t}</h3><p>{d}</p><small>{s}</small></div>' for i, (t, d, s) in enumerate(L["steps"]))
    def case(img, cat, t, d, tags, big=False):
        return (f'<article class="case rv"><div class="img"><img src="{pre}assets/img/{img}.webp" alt="{t}" loading="lazy" width="1200" height="750"></div>'
                f'<div class="b"><small>{cat}</small><h3>{t}</h3><p>{d}</p><div class="tags">{"".join(f"<span>{x}</span>" for x in tags)}</div></div></article>')
    c1, c2 = L["cases"]
    cm = L["case_more"]
    cases = (case(*c1) + '<div class="col">' + case(*c2)
             + f'<article class="case rv"><div class="b"><small>{cm[0]}</small><h3 class="fill">{cm[1]}</h3><p class="fill">{cm[2]}</p></div></article></div>')
    quotes = "".join(f'<figure class="q rv d{i}"><p>{L["quote"][0]}</p><figcaption class="who">{L["quote"][1]}</figcaption></figure>' for i in range(3))
    faq = "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in L["faq"])
    F = L["f"]
    chips = "".join(f'<label><input type="radio" name="type" value="{t}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, t in enumerate(F["types"]))
    budgets = "".join(f"<option>{b}</option>" for b in F["budgets"])
    cinfo = "".join(f'<li><span class="ic">{ic(k)}</span>{v}</li>' for k, v in zip(["chat", "mail", "pin", "clock"], L["ct_info"]))
    fsp = "".join(f'<li><a href="{u}"><i style="--c:{c}"></i>{nm}</a></li>' for (u, c), nm in zip(SPACE_URLS, L["spaces"]))
    fsvc = "".join(f'<li><a href="#services">{x}</a></li>' for x in L["ft_svc"])
    ld = ('{"@context":"https://schema.org","@type":"ProfessionalService","name":"SOFT4DZ","url":"' + DOMAIN +
          '","logo":"' + DOMAIN + '/assets/img/logo.png","image":"' + DOMAIN + '/assets/img/og.jpg","email":"contact@soft4dz.com","telephone":"+213550312783",'
          '"address":{"@type":"PostalAddress","addressLocality":"Staoueli","addressRegion":"Alger","addressCountry":"DZ"},'
          '"openingHours":"Mo-Su 09:00-23:00","areaServed":"DZ","knowsLanguage":["fr","ar","en"]}')
    faq_ld = ('{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + ",".join(
        '{"@type":"Question","name":' + json_str(q) + ',"acceptedAnswer":{"@type":"Answer","text":' + json_str(a) + "}}" for q, a in L["faq"]) + "]}")
    fonts = ("family=IBM+Plex+Sans+Arabic:wght@400;500;600;700" if lang == "ar" else "family=Manrope:wght@400;500;600;700;800") + "&family=Sora:wght@600;700;800"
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
<meta name="theme-color" content="#070d1c">
<link rel="icon" type="image/png" href="{pre}assets/img/logo.png">
<link rel="preload" as="image" href="{pre}assets/img/hero.webp" media="(min-width:821px)">
<link rel="preload" as="image" href="{pre}assets/img/hero-m.webp" media="(max-width:820px)">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/css/style.css">
<script type="application/ld+json">{ld}</script>
<script type="application/ld+json">{faq_ld}</script>
</head>
<body>
<div class="spaces"><div class="w"><nav aria-label="SOFT4DZ">{spaces}</nav><div class="lang">{langs}</div></div></div>
<header class="hd"><div class="w">
  <a class="brand" href="{pre or './'}"><img src="{pre}assets/img/logo.png" alt="" width="29" height="36">SOFT4DZ</a>
  <nav class="mnav" aria-label="Menu">{mnav}</nav>
  <button class="burger" aria-label="Menu">☰</button>
</div></header>
<nav class="drawer" aria-label="Menu"><button class="x" aria-label="×">×</button>{drawer}</nav>

<main>
<section class="hero" data-img="{pre}assets/img/hero.webp" aria-label="SOFT4DZ">
  <div class="stick">
    <canvas aria-hidden="true"></canvas>
    <div class="shade"></div>
    <div class="copy"><div class="w" style="position:relative;height:420px">{stages}</div></div>
    <div class="prog"><span>{L['scroll']}</span><span class="bar"><b></b></span></div>
  </div>
</section>

<div class="proof"><div class="w">{proof}</div></div>

<section class="sec" id="univers"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['univ_t'][0]}</span><h2>{L['univ_t'][1]}</h2><p>{L['univ_t'][2]}</p></div>
  <div class="univ">{univ}</div>
</div></section>

<section class="sec" id="services" style="padding-top:0"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['svc_t'][0]}</span><h2>{L['svc_t'][1]}</h2><p>{L['svc_t'][2]}</p></div>
  <div class="svc">{svc}</div>
</div></section>

<section class="sec" id="logiciels" style="background:var(--bg2);border-block:1px solid var(--line)"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['soft_t'][0]}</span><h2>{L['soft_t'][1]}</h2><p>{L['soft_t'][2]}</p></div>
  <div class="softs">{softs}</div>
</div></section>

<section class="sec"><div class="w why">
  <div class="vis rv"><img src="{pre}assets/img/hero-m.webp" alt="" loading="lazy" width="1200" height="670">
    <div class="tag"><b>{L['why_tag'][0]}</b>{L['why_tag'][1]}</div></div>
  <div><div class="sh rv" style="margin-bottom:38px"><span class="eyebrow">{L['why_t'][0]}</span><h2>{L['why_t'][1]}</h2></div><div class="wl">{why}</div></div>
</div></section>

<section class="sec" style="padding-top:0"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['steps_t'][0]}</span><h2>{L['steps_t'][1]}</h2></div>
  <div class="steps">{steps}</div>
</div></section>

<section class="sec" id="realisations" style="padding-top:0"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['cases_t'][0]}</span><h2>{L['cases_t'][1]}</h2></div>
  <div class="cases">{cases}</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="w">
  <div class="sh rv"><span class="eyebrow">{L['quotes_t'][0]}</span><h2>{L['quotes_t'][1]}</h2></div>
  <div class="quotes">{quotes}</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="w">
  <div class="sh c rv"><span class="eyebrow">{L['faq_t'][0]}</span><h2>{L['faq_t'][1]}</h2></div>
  <div class="faq">{faq}</div>
</div></section>

<section class="sec" id="contact" style="padding-top:0"><div class="w"><div class="contact rv">
  <div><span class="eyebrow">{L['ct'][0]}</span><h2>{L['ct'][1]}</h2><p class="lead">{L['ct'][2]}</p><ul class="cl">{cinfo}</ul></div>
  <form class="dv" action="{pre}contact.php" method="post">
    <input type="hidden" name="lang" value="{lang}">
    <div class="full"><label>{F['type']}</label><div class="chips" style="margin-top:8px">{chips}</div></div>
    <label>{F['name']}<input name="name" required autocomplete="name"></label>
    <label>{F['company']}<input name="company" autocomplete="organization"></label>
    <label>{F['phone']}<input name="phone" type="tel" required autocomplete="tel" dir="ltr"></label>
    <label>{F['email']}<input name="email" type="email" autocomplete="email" dir="ltr"></label>
    <label class="full">{F['budget']}<select name="budget">{budgets}</select></label>
    <label class="full">{F['msg']}<textarea name="message" required></textarea></label>
    <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
    <div class="full"><button class="btn btn-or" type="submit" style="width:100%">{F['send']}</button><p class="fnote" style="margin-top:10px">{F['note']}</p></div>
  </form>
</div></div></section>
</main>

<footer class="ft"><div class="w">
  <div class="fg">
    <div><a class="brand" href="{pre or './'}" style="margin-bottom:14px"><img src="{pre}assets/img/logo.png" alt="" width="29" height="36">SOFT4DZ</a><p>{L['ft_desc']}</p></div>
    <div><h4>{L['ft_cols'][0]}</h4><ul>{fsvc}</ul></div>
    <div class="sp"><h4>{L['ft_cols'][1]}</h4><ul>{fsp}</ul></div>
    <div><h4>{L['ft_cols'][2]}</h4><ul>{"".join(f"<li>{x}</li>" for x in L['ct_info'][:3])}</ul></div>
  </div>
  <div class="cp"><span>© 2026 SOFT4DZ. {L['rights']}</span><span>{L['ft_legal'][0]} · {L['ft_legal'][1]}</span></div>
</div></footer>

<div class="mbar"><a class="btn btn-gl" href="{wa}" target="_blank" rel="noopener">{ic("chat")}{L['mbar'][0]}</a><a class="btn btn-or" href="#contact">{L['mbar'][1]}</a></div>
<script src="{pre}assets/js/main.js" defer></script>
</body>
</html>
"""

def json_str(s):
    import json
    return json.dumps(s, ensure_ascii=False)

if __name__ == "__main__":
    for lang in T:
        out = ROOT / ("index.html" if lang == "fr" else f"{lang}/index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
        print("ok", out.relative_to(ROOT))
