from pathlib import Path
import html
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "site"
OUT = ROOT / "dist"
ASSET_DIR = SOURCE / "assets"

PAGES = [
    {
        "key": "home", "fr": "", "en": "en/",
        "title_fr": "Chef Cuisto Food — Le savoir-faire camerounais, des saveurs sans frontières.",
        "title_en": "Chef Cuisto Food — Cameroonian know-how, flavours without borders.",
        "desc_fr": "Découvrez Chef Cuisto Food, entreprise agroalimentaire camerounaise et créatrice des marinades Chef Cuisto : Poulet, Viande et Poisson.",
        "desc_en": "Meet Chef Cuisto Food, a Cameroonian food company and creator of Chef Cuisto marinades: Chicken, Meat and Fish.",
        "label_fr": "Accueil", "label_en": "Home"
    },
    {
        "key": "about", "fr": "a-propos/", "en": "en/about/",
        "title_fr": "À propos de Chef Cuisto Food — Notre histoire, notre mission, notre vision",
        "title_en": "About Chef Cuisto Food — Our story, mission and vision",
        "desc_fr": "L’histoire d’une solution imaginée dans une cuisine familiale, au service d’une cuisine savoureuse, pratique et accessible.",
        "desc_en": "The story of a solution imagined in a family kitchen, for flavourful, practical and accessible cooking.",
        "label_fr": "À propos", "label_en": "About us"
    },
    {
        "key": "products", "fr": "produits/", "en": "en/products/",
        "title_fr": "Nos marinades Chef Cuisto — Poulet, Viande et Poisson",
        "title_en": "Chef Cuisto marinades — Chicken, Meat and Fish",
        "desc_fr": "Découvrez les trois marinades Chef Cuisto en sachets de 35 g. Les visuels de sachets présentés sont des maquettes provisoires.",
        "desc_en": "Discover the three Chef Cuisto marinades in 35 g sachets. Sachet visuals shown are provisional mockups.",
        "label_fr": "Nos produits", "label_en": "Our products"
    },
    {
        "key": "quality", "fr": "qualite/", "en": "en/quality/",
        "title_fr": "Qualité et engagements — Chef Cuisto Food",
        "title_en": "Quality and commitments — Chef Cuisto Food",
        "desc_fr": "La qualité, l’hygiène, la sécurité alimentaire et une démarche de prévention inspirée des principes HACCP, sans revendication de certification.",
        "desc_en": "Quality, hygiene, food safety and a preventive approach informed by HACCP principles, without claiming certification.",
        "label_fr": "Qualité & engagements", "label_en": "Quality & commitments"
    },
    {
        "key": "recipes", "fr": "recettes/", "en": "en/recipes/",
        "title_fr": "Nos recettes — Des idées cuisinées avec Chef Cuisto",
        "title_en": "Our recipes — Ideas made with Chef Cuisto",
        "desc_fr": "Des idées à préparer autour des marinades Chef Cuisto Poulet, Viande et Poisson. Les fiches détaillées seront publiées progressivement.",
        "desc_en": "Cooking inspiration with Chef Cuisto Chicken, Meat and Fish marinades. Full recipe cards will be added progressively.",
        "label_fr": "Nos recettes", "label_en": "Our recipes"
    },
    {
        "key": "contact", "fr": "contact/", "en": "en/contact/",
        "title_fr": "Contact — Chef Cuisto Food à Douala, Cameroun",
        "title_en": "Contact — Chef Cuisto Food in Douala, Cameroon",
        "desc_fr": "Prenez contact avec Chef Cuisto Food. L’entreprise est située à Douala, au Cameroun. Les coordonnées professionnelles seront ajoutées dès confirmation.",
        "desc_en": "Get in touch with Chef Cuisto Food. The company is based in Douala, Cameroon. Professional contact details will be added once confirmed.",
        "label_fr": "Contact", "label_en": "Contact"
    },
]

PRODUCTS = {
    "fr": [
        ("Poulet", "Pour une volaille généreuse en saveurs.", "chicken", "Une marinade pensée pour accompagner le poulet et simplifier son assaisonnement."),
        ("Viande", "Le goût des épices, simplement.", "meat", "Une préparation pratique pour donner du caractère aux viandes."),
        ("Poisson", "Les saveurs du terroir à l’honneur.", "fish", "Une alliance aromatique pour accompagner les poissons et inspirer la cuisine du quotidien."),
    ],
    "en": [
        ("Chicken", "For poultry full of flavour.", "chicken", "A marinade made to complement chicken and simplify seasoning."),
        ("Meat", "The taste of spices, made simple.", "meat", "A practical blend to bring character to meat dishes."),
        ("Fish", "A celebration of local flavours.", "fish", "An aromatic blend for fish, and inspiration for everyday cooking."),
    ],
}

NAV = {
    "fr": [("home", "Accueil"), ("about", "À propos"), ("products", "Nos produits"), ("quality", "Qualité"), ("recipes", "Recettes"), ("contact", "Contact")],
    "en": [("home", "Home"), ("about", "About us"), ("products", "Products"), ("quality", "Quality"), ("recipes", "Recipes"), ("contact", "Contact")],
}

TEXT = {
    "fr": {
        "eyebrow": "Entreprise agroalimentaire camerounaise",
        "tagline": "Le savoir-faire camerounais, des saveurs sans frontières.",
        "support": "Une qualité accessible. Des saveurs authentiques. Une ambition internationale.",
        "hero_title": "Le goût du fait maison.\nLa simplicité en plus.",
        "hero_desc": "Des épices et assaisonnements pensés au Cameroun pour rendre chaque repas plus savoureux, plus pratique et accessible à tous.",
        "explore": "Découvrir nos produits", "story_link": "Notre histoire", "crafted": "Imaginé à Douala · Inspiré par le terroir",
        "home_intro": "Les bons gestes, les bonnes saveurs — sans compliquer le quotidien.",
        "home_intro_body": "Chef Cuisto Food imagine des solutions culinaires pratiques qui font gagner du temps et mettent à l’honneur les goûts et traditions du Cameroun.",
        "products_title": "La gamme Chef Cuisto", "products_sub": "Trois marinades, mille façons de cuisiner.",
        "mockup": "Maquette provisoire", "weight": "Sachet · 35 g", "details": "Découvrir la gamme", "quality_title": "Le goût, avec attention.",
        "quality_body": "Du choix des ingrédients à l’hygiène et à la sécurité alimentaire, notre ambition est de construire une qualité constante, attentive et proche des consommateurs.",
        "quality_link": "Nos engagements", "recipes_title": "À vos fourneaux", "recipes_sub": "Des idées de recettes à découvrir bientôt.",
        "recipes_link": "Explorer les recettes", "story_title": "Une idée née dans la vraie vie.",
        "story_teaser": "Les longues journées ont inspiré une idée simple : faciliter la préparation des repas sans renoncer aux saveurs.",
        "mission_title": "Notre mission", "mission": "Rendre la cuisine savoureuse, pratique et accessible à tous grâce à des produits de qualité, des mélanges d’épices et de condiments déjà préparés et dosés à des prix accessibles. Faire gagner du temps, faciliter les repas et valoriser les traditions culinaires camerounaises.",
        "audience_title": "Pour celles et ceux qui cuisinent au quotidien", "audience": ["Familles et personnes actives qui manquent de temps", "Étudiants et budgets à maîtriser", "Cuisiniers qui veulent simplifier leurs mélanges d’épices", "Chefs et professionnels de la restauration"],
        "story_title_full": "Une solution pratique, née dans une cuisine familiale.",
        "story_body": "Femme mariée, mère et professionnelle à temps plein, la fondatrice enchaînait les longues journées et rentrait souvent tard. À la maison, préparer les épices, les assaisonnements et les condiments, puis assaisonner la viande, le poulet ou le poisson, ajoutait encore une étape avant la cuisson. Elle a constaté que le manque de temps réduisait souvent celui consacré à la préparation.\n\nEn développant des marinades pour faciliter les repas de sa famille, elle a trouvé une solution pratique pour gagner du temps. L’intérêt d’un collègue pour ses préparations a ensuite fait naître l’idée de les commercialiser et de créer Chef Cuisto.",
        "vision_title": "Notre vision", "vision": "Faire de Chef Cuisto Food une entreprise agroalimentaire camerounaise de référence dans l’univers des épices, assaisonnements et solutions culinaires. Construire une marque forte, authentique et durable, valoriser le savoir-faire local et les ressources du terroir, avec un positionnement premium accessible et une ambition qui rayonne du Cameroun vers le monde.",
        "values_title": "Ce qui nous guide", "values": [("Accessibilité", "Des solutions culinaires pensées pour différents budgets."), ("Qualité", "Une attention portée aux ingrédients, aux saveurs et à la sécurité alimentaire."), ("Praticité & innovation", "Des produits qui facilitent la préparation des repas."), ("Valorisation du terroir", "Des épices, des goûts et des traditions culinaires camerounaises mis à l’honneur.")],
        "vision_points": ["Travailler progressivement avec des producteurs et fournisseurs camerounais.", "Participer à la valorisation des matières premières agricoles locales et favoriser la transformation sur place.", "Réduire progressivement la dépendance aux produits finis importés.", "Contribuer à la création d’emplois, au transfert de compétences et au développement des savoir-faire agroalimentaires.", "Développer progressivement une gamme de marinades, sauces, assaisonnements, mélanges d’épices et rehausseurs de goût."],
        "quality_intro": "Nous voulons des produits pratiques, savoureux et conçus avec attention pour celles et ceux qui les utilisent.",
        "quality_points": [("Bien-être des consommateurs", "Proposer des solutions culinaires simples à utiliser, pensées pour faciliter la vie en cuisine."), ("Qualité & goût", "Prêter attention aux ingrédients, aux saveurs et à la régularité des préparations."), ("Hygiène & sécurité alimentaire", "Faire de la propreté, de la maîtrise des manipulations et de la prévention des risques des priorités."), ("Amélioration continue", "La démarche qualité s’inscrit dans l’esprit des principes HACCP. Aucune certification n’est revendiquée sur ce site." )],
        "quality_note": "Les informations sur les procédés, contrôles et reconnaissances seront précisées au fur et à mesure de leur validation.",
        "recipe_intro": "Les recettes et photos seront ajoutées progressivement. Les visuels présents sont des inspirations culinaires, pas des fiches-recettes officielles complètes.",
        "recipe_cards": [("Poulet", "Idée autour de la marinade Chef Cuisto Poulet.", "/manus-storage/public/async-images/eudfXDFH2wvUUyTGYoyLRt/image-1.webp", "chicken"), ("Viande", "Une inspiration grillée avec la marinade Chef Cuisto Viande.", "/manus-storage/public/async-images/eudfXDFH2wvUUyTGYoyLRt/image-3.webp", "meat"), ("Poisson", "Une idée parfumée avec la marinade Chef Cuisto Poisson.", "/manus-storage/public/async-images/eudfXDFH2wvUUyTGYoyLRt/image-2.webp", "fish")],
        "recipe_pending": "Fiche détaillée à venir", "contact_intro": "Nous serons ravis d’échanger avec vous. Les coordonnées officielles sont en cours de confirmation.",
        "location": "Douala, Cameroun", "location_label": "Nous trouver", "contact_pending": "Téléphone et e-mail professionnels à communiquer.",
        "social_pending": "Les liens vers les réseaux sociaux officiels seront ajoutés dès qu’ils seront communiqués.", "no_form": "Les coordonnées complètes seront publiées ici après confirmation.",
        "cta_title": "De la cuisine du Cameroun à votre table.", "cta_body": "Découvrez une approche pratique et authentique des saveurs du quotidien.",
        "footer_note": "Une entreprise camerounaise, une ambition sans frontières.", "quality_mark": "Qualité · Praticité · Terroir",
        "switch_lang": "English", "menu": "Ouvrir le menu", "breadcrumb_home": "Accueil", "page_titles": {"about": "Notre histoire, nos convictions, notre ambition.", "products": "Les saveurs du quotidien, en toute simplicité.", "quality": "La confiance se construit à chaque étape.", "recipes": "Le goût commence avec de bonnes idées.", "contact": "Échangeons autour des saveurs."},
        "page_desc": {"about": "Découvrez le parcours, la mission et la vision de Chef Cuisto Food.", "products": "Trois marinades pensées pour inspirer une cuisine généreuse et pratique.", "quality": "Nos engagements pour le goût, la qualité et la sécurité alimentaire.", "recipes": "Des idées culinaires à réaliser avec les marinades Chef Cuisto.", "contact": "Retrouvez Chef Cuisto Food à Douala, Cameroun."}
    },
    "en": {
        "eyebrow": "Cameroonian food company", "tagline": "Cameroonian know-how, flavours without borders.",
        "support": "Accessible quality. Authentic flavours. An international ambition.",
        "hero_title": "The taste of home.\nMade simpler.",
        "hero_desc": "Spices and seasonings imagined in Cameroon to make every meal more flavourful, more practical and accessible to all.",
        "explore": "Discover our products", "story_link": "Our story", "crafted": "Imagined in Douala · Inspired by our land",
        "home_intro": "Good ingredients, thoughtful flavours — without making everyday cooking harder.",
        "home_intro_body": "Chef Cuisto Food creates practical culinary solutions that save time and celebrate the tastes and traditions of Cameroon.",
        "products_title": "The Chef Cuisto range", "products_sub": "Three marinades. Countless ways to cook.",
        "mockup": "Provisional mockup", "weight": "Sachet · 35 g", "details": "Discover the range", "quality_title": "Flavour, with care.",
        "quality_body": "From ingredient choices to hygiene and food safety, our ambition is to build consistent, thoughtful quality that stays close to consumers.",
        "quality_link": "Our commitments", "recipes_title": "Into the kitchen", "recipes_sub": "Recipe inspiration coming soon.",
        "recipes_link": "Explore recipes", "story_title": "An idea born from everyday life.",
        "story_teaser": "Long days inspired a simple idea: make meal preparation easier without giving up flavour.",
        "mission_title": "Our mission", "mission": "To make cooking flavourful, practical and accessible to all through quality products and pre-prepared, measured spice and condiment blends at accessible prices. To save time, make meals easier to prepare and celebrate Cameroonian culinary traditions.",
        "audience_title": "For everyone who cooks every day", "audience": ["Families and busy people short on time", "Students and budget-conscious cooks", "Anyone who wants to simplify spice blends", "Chefs and food-service professionals"],
        "story_title_full": "A practical solution, born in a family kitchen.",
        "story_body": "A wife, mother and full-time professional, the founder often came home late after long days. At home, preparing spices, seasonings and condiments, then seasoning meat, chicken or fish, added another step before cooking. She saw how a lack of time could leave less room for preparation.\n\nBy developing marinades to make meals easier for her family, she found a practical way to save time. A colleague's interest in her preparations then sparked the idea of bringing them to market and creating Chef Cuisto.",
        "vision_title": "Our vision", "vision": "To make Chef Cuisto Food a leading Cameroonian food company in spices, seasonings and culinary solutions. To build a strong, authentic and lasting brand, value local know-how and the resources of our land, and combine accessible premium positioning with an ambition that reaches from Cameroon to the world.",
        "values_title": "What guides us", "values": [("Accessibility", "Culinary solutions designed for different budgets."), ("Quality", "Care for ingredients, flavours and food safety."), ("Practicality & innovation", "Products that make meal preparation easier."), ("Celebrating our land", "Cameroonian spices, tastes and culinary traditions." )],
        "vision_points": ["Gradually work with Cameroonian producers and suppliers.", "Help highlight local agricultural raw materials and encourage local processing.", "Gradually reduce reliance on imported finished products.", "Contribute to jobs, skills transfer and the development of food-sector know-how.", "Gradually develop marinades, sauces, seasonings, spice blends and flavour enhancers."],
        "quality_intro": "We want practical, flavourful products made with care for the people who use them.",
        "quality_points": [("Consumer wellbeing", "Offer straightforward culinary solutions that make life in the kitchen easier."), ("Quality & flavour", "Pay attention to ingredients, flavour and consistency."), ("Hygiene & food safety", "Make cleanliness, careful handling and risk prevention priorities."), ("Continuous improvement", "Our quality approach is informed by HACCP principles. This website does not claim any certification.")],
        "quality_note": "Information about processes, checks and recognitions will be added as it is confirmed.",
        "recipe_intro": "Recipes and photos will be added over time. The visuals shown are culinary inspiration, not complete official recipe cards.",
        "recipe_cards": [("Chicken", "An idea with Chef Cuisto Chicken marinade.", "/manus-storage/public/async-images/eudfXDFH2wvUUyTGYoyLRt/image-1.webp", "chicken"), ("Meat", "A grilled inspiration with Chef Cuisto Meat marinade.", "/manus-storage/public/async-images/eudfXDFH2wvUUyTGYoyLRt/image-3.webp", "meat"), ("Fish", "A fragrant idea with Chef Cuisto Fish marinade.", "/manus-storage/public/async-images/eudfXDFH2wvUUyTGYoyLRt/image-2.webp", "fish")],
        "recipe_pending": "Full recipe coming soon", "contact_intro": "We would be glad to hear from you. Official contact details are being confirmed.",
        "location": "Douala, Cameroon", "location_label": "Find us", "contact_pending": "Professional phone and email to be shared.",
        "social_pending": "Links to official social channels will be added once provided.", "no_form": "Full contact details will be published here once confirmed.",
        "cta_title": "From Cameroonian kitchens to your table.", "cta_body": "Discover a practical, authentic approach to everyday flavour.",
        "footer_note": "A Cameroonian company, an ambition without borders.", "quality_mark": "Quality · Practicality · Local roots",
        "switch_lang": "Français", "menu": "Open menu", "breadcrumb_home": "Home", "page_titles": {"about": "Our story, our beliefs, our ambition.", "products": "Everyday flavours, made simple.", "quality": "Trust is built at every step.", "recipes": "Good ideas are where flavour begins.", "contact": "Let's talk about flavour."},
        "page_desc": {"about": "Discover the story, mission and vision of Chef Cuisto Food.", "products": "Three marinades made to inspire generous, practical cooking.", "quality": "Our commitments to flavour, quality and food safety.", "recipes": "Cooking inspiration with Chef Cuisto marinades.", "contact": "Find Chef Cuisto Food in Douala, Cameroon."}
    }
}


def page_href(locale, key):
    page = next(item for item in PAGES if item["key"] == key)
    return "/" + page[locale]


def esc(value):
    return html.escape(str(value), quote=True)


def logo(locale="fr"):
    home = page_href(locale, "home")
    company = "Entreprise agroalimentaire" if locale == "fr" else "Food company"
    promise = "Saveurs · Qualité · Innovation" if locale == "fr" else "Flavour · Quality · Innovation"
    aria = "Chef Cuisto Food, accueil" if locale == "fr" else "Chef Cuisto Food, home"
    return f'<a class="brand" href="{esc(home)}" aria-label="{esc(aria)}"><span class="brand-wordmark"><strong>Chef Cuisto</strong><em> Food</em></span><span class="brand-divider" aria-hidden="true"></span><span class="brand-description">{esc(company)}<small>{esc(promise)}</small></span></a>'


def header(locale, active):
    t = TEXT[locale]
    links = []
    for key, label in NAV[locale]:
        links.append(f'<a href="{esc(page_href(locale, key))}"{(" aria-current=\"page\"" if key == active else "")}>{esc(label)}</a>')
    current_fr = " is-active" if locale == "fr" else ""
    current_en = " is-active" if locale == "en" else ""
    lang_switch = f'<span class="language-pill" aria-label="Language"><a class="{current_fr.strip()}" href="{esc(page_href("fr", active))}" lang="fr">FR</a><a class="{current_en.strip()}" href="{esc(page_href("en", active))}" lang="en">EN</a></span>'
    return f'''<a class="skip-link" href="#contenu">{ "Aller au contenu" if locale == "fr" else "Skip to content" }</a>
<header class="site-header"><div class="header-inner">{logo(locale)}<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav" aria-label="{esc(t['menu'])}"><span></span><span></span></button><nav class="main-nav" id="main-nav" aria-label="Navigation principale">{''.join(links)}{lang_switch}</nav></div></header>'''


def footer(locale):
    t = TEXT[locale]
    nav = ''.join(f'<a href="{esc(page_href(locale, key))}">{esc(label)}</a>' for key, label in NAV[locale])
    return f'''<footer class="site-footer"><div class="footer-top"><div>{logo(locale)}<p>{esc(t['footer_note'])}</p></div><div class="footer-links"><span class="footer-label">{ "Explorer" if locale == "fr" else "Explore" }</span>{nav}</div><div class="footer-location"><span class="footer-label">{esc(t['location_label'])}</span><p>{esc(t['location'])}</p><p class="footer-small">{esc(t['tagline'])}</p></div></div><div class="footer-bottom"><span>© 2026 Chef Cuisto Food</span><span>{esc(t['quality_mark'])}</span><a href="{esc(page_href(locale, 'contact'))}">{ "Nous contacter" if locale == "fr" else "Contact us" }</a></div></footer>'''


def pack(index, product, locale):
    name, sub, tone, desc = product
    return f'''<article class="product-card"><div class="pack-stage"><span class="pack-number">0{index}</span><div class="pouch pouch-{tone}"><div class="pouch-top"></div><div class="pouch-seal"></div><div class="pouch-copy"><span class="pouch-brand">Chef Cuisto</span><span class="pouch-product">{esc(name)}</span><span class="pouch-type">{ "MARINADE" if locale == "fr" else "MARINADE" }</span><span class="pouch-ingredient" aria-hidden="true">✳</span><span class="pouch-weight">35 g</span></div><div class="pouch-bottom"></div></div><span class="mockup-stamp">{esc(TEXT[locale]['mockup'])}</span></div><div class="product-copy"><span class="small-label">{esc(TEXT[locale]['weight'])}</span><h3>{esc(name)}</h3><p class="product-sub">{esc(sub)}</p><p>{esc(desc)}</p></div></article>'''


def hero_packs(locale):
    labels = ["Poulet", "Viande", "Poisson"] if locale == "fr" else ["Chicken", "Meat", "Fish"]
    tones = ["chicken", "meat", "fish"]
    packs = []
    for index, (name, tone) in enumerate(zip(labels, tones), 1):
        packs.append(f'''<div class="showcase-pouch pouch-{tone}"><span class="showcase-brand">Chef Cuisto</span><span class="showcase-category">{ "MARINADE" if locale == "fr" else "MARINADE" }</span><strong>{esc(name)}</strong><span class="showcase-flavour">{ "Saveur authentique" if locale == "fr" else "Authentic flavour" }</span><span class="showcase-weight">35 g</span><span class="showcase-badge">0{index}</span></div>''')
    return ''.join(packs)


def home_content(locale):
    t = TEXT[locale]
    products = ''.join(pack(i + 1, p, locale) for i, p in enumerate(PRODUCTS[locale]))
    hero_line = "Des produits alimentaires" if locale == "fr" else "Food products"
    hero_accent = "qui régalent votre quotidien" if locale == "fr" else "to brighten every day"
    hero_desc = "Chef Cuisto Food est une entreprise agroalimentaire camerounaise qui développe des produits savoureux, pratiques et de qualité, inspirés de notre riche patrimoine culinaire." if locale == "fr" else "Chef Cuisto Food is a Cameroonian food company developing flavourful, practical, quality products inspired by our rich culinary heritage."
    showcase_title = "Notre gamme" if locale == "fr" else "Our range"
    ribbon = "Marinades" if locale == "fr" else "Marinades"
    benefits = [("✦", "Ingrédients", "soigneusement sélectionnés"), ("✓", "Qualité &", "sécurité alimentaire"), ("✧", "Saveurs", "authentiques et variées"), ("✳", "Innovation", "au service de votre cuisine")] if locale == "fr" else [("✦", "Ingredients", "thoughtfully selected"), ("✓", "Quality &", "food safety"), ("✧", "Flavours", "authentic and varied"), ("✳", "Innovation", "for your kitchen")]
    benefit_html = ''.join(f'<div class="benefit-item"><span class="benefit-icon" aria-hidden="true">{icon}</span><span><strong>{esc(title)}</strong><small>{esc(subtitle)}</small></span></div>' for icon, title, subtitle in benefits)
    mission_title = "Notre mission" if locale == "fr" else "Our mission"
    mission_copy = "Proposer des produits alimentaires de qualité, alliant authenticité, praticité et plaisir, pour enrichir la cuisine des familles d’ici et d’ailleurs." if locale == "fr" else "To offer quality food products that bring together authenticity, convenience and enjoyment, enriching family kitchens here and beyond."
    return f'''<section class="home-showcase"><div class="home-showcase-copy"><p class="eyebrow"><span class="eyebrow-line"></span>{esc(t['eyebrow'])}</p><h1>{esc(hero_line)}<em>{esc(hero_accent)}</em></h1><span class="headline-rule"></span><p class="hero-lede">{esc(hero_desc)}</p><div class="hero-actions"><a class="button button-red" href="{esc(page_href(locale, 'products'))}">{esc(t['explore'])}<span aria-hidden="true">→</span></a><a class="text-link" href="{esc(page_href(locale, 'about'))}">{esc(t['story_link'])}<span aria-hidden="true">→</span></a></div><p class="hero-caption"><span class="gold-dot"></span>{esc(t['crafted'])}</p></div><div class="home-showcase-products"><div class="showcase-title"><span>{esc(showcase_title)}</span><strong>Chef Cuisto</strong><em>{esc(ribbon)}</em></div><div class="showcase-packs">{hero_packs(locale)}</div><span class="showcase-note">{esc(t['mockup'])} · 35 g</span><span class="showcase-leaf leaf-one" aria-hidden="true">✦</span><span class="showcase-leaf leaf-two" aria-hidden="true">✧</span></div><span class="gold-curve" aria-hidden="true"></span></section>
<section class="benefits-bar" aria-label="{ "Nos engagements" if locale == "fr" else "Our commitments" }">{benefit_html}</section>
<section class="mission-showcase section-wrap"><div class="mission-photo" role="img" aria-label="{ "Poulet grillé aux épices, inspiration de cuisine camerounaise" if locale == "fr" else "Spiced grilled chicken, inspired by Cameroonian cooking" }"><span class="photo-caption">{ "LE GOÛT DU PARTAGE" if locale == "fr" else "MADE FOR SHARING" }</span></div><div class="mission-copy"><p class="overline">01 / {esc(mission_title).upper()}</p><h2>{esc(mission_title)}<br><em>{ "au quotidien" if locale == "fr" else "every day" }</em></h2><span class="headline-rule"></span><p class="lead-copy">{esc(mission_copy)}</p><a class="text-link" href="{esc(page_href(locale, 'about'))}">{esc(t['story_link'])}<span aria-hidden="true">→</span></a></div></section>
<section class="product-section section-wrap"><div class="section-heading"><div><p class="overline">02 / CHEF CUISTO</p><h2>{esc(t['products_title'])}</h2><p class="section-subtitle">{esc(t['products_sub'])}</p></div><a class="text-link" href="{esc(page_href(locale, 'products'))}">{esc(t['details'])}<span aria-hidden="true">→</span></a></div><div class="product-grid">{products}</div></section>
<section class="quality-strip"><div class="quality-image"></div><div class="quality-text"><p class="overline">03 / { "NOTRE ENGAGEMENT" if locale == "fr" else "OUR COMMITMENT" }</p><h2>{esc(t['quality_title'])}</h2><p>{esc(t['quality_body'])}</p><a class="text-link light-link" href="{esc(page_href(locale, 'quality'))}">{esc(t['quality_link'])}<span aria-hidden="true">→</span></a><span class="quality-scribble" aria-hidden="true">CCF</span></div></section>
<section class="story-preview section-wrap"><div class="story-number">04 <span>—</span></div><div><p class="overline">{ "NOS RACINES" if locale == "fr" else "OUR ROOTS" }</p><h2>{esc(t['story_title'])}</h2><p class="lead-copy">{esc(t['story_teaser'])}</p><a class="text-link" href="{esc(page_href(locale, 'about'))}">{esc(t['story_link'])}<span aria-hidden="true">→</span></a></div><div class="story-signature">{esc(t['tagline'])}</div></section>
<section class="recipes-preview section-wrap"><div class="section-heading"><div><p class="overline">05 / { "À TABLE" if locale == "fr" else "AT THE TABLE" }</p><h2>{esc(t['recipes_title'])}</h2><p class="section-subtitle">{esc(t['recipes_sub'])}</p></div><a class="text-link" href="{esc(page_href(locale, 'recipes'))}">{esc(t['recipes_link'])}<span aria-hidden="true">→</span></a></div>{recipe_tiles(locale)}</section>'''


def recipe_tiles(locale):
    t = TEXT[locale]
    cards = []
    for idx, (name, desc, img, tone) in enumerate(t["recipe_cards"], 1):
        cards.append(f'''<a class="recipe-tile recipe-{tone}" href="{esc(page_href(locale, 'recipes'))}"><img src="{esc(img)}" alt="{esc(name)} — {esc(desc)}" loading="lazy"><span class="recipe-index">0{idx}</span><span class="recipe-name">{esc(name)}<small>{esc(t['recipe_pending'])}</small></span><span class="recipe-arrow" aria-hidden="true">↗</span></a>''')
    return '<div class="recipe-grid">' + ''.join(cards) + '</div>'


def about_content(locale):
    t = TEXT[locale]
    audience = ''.join(f'<li><span class="list-mark">✳</span>{esc(item)}</li>' for item in t['audience'])
    values = ''.join(f'<article class="value-card"><span class="value-star" aria-hidden="true">✳</span><h3>{esc(name)}</h3><p>{esc(desc)}</p></article>' for name, desc in t['values'])
    points = ''.join(f'<li>{esc(item)}</li>' for item in t['vision_points'])
    story = '<br><br>'.join(esc(p) for p in t['story_body'].split('\n\n'))
    return f'''<section class="page-hero page-hero-about"><div class="page-hero-copy"><p class="eyebrow"><span class="eyebrow-line"></span>CHEF CUISTO FOOD · { "À PROPOS" if locale == "fr" else "ABOUT US" }</p><h1>{esc(t['page_titles']['about'])}</h1><p class="hero-lede">{esc(t['page_desc']['about'])}</p></div><div class="page-hero-ornament">CCF<br><span>— DOUALA</span></div></section>
<section class="story-detail section-wrap"><div class="section-side"><p class="overline">01 / { "NOTRE HISTOIRE" if locale == "fr" else "OUR STORY" }</p><span class="giant-mark">C<span>.</span></span></div><div class="story-detail-copy"><h2>{esc(t['story_title_full'])}</h2><p class="lead-copy">{story}</p></div></section>
<section class="mission-band"><div class="mission-label"><p class="overline">02 / {esc(t['mission_title']).upper()}</p><span class="big-number">01</span></div><div><h2>{esc(t['mission'])}</h2><h3>{esc(t['audience_title'])}</h3><ul class="clean-list audience-list">{audience}</ul></div></section>
<section class="vision-section section-wrap"><div><p class="overline">03 / {esc(t['vision_title']).upper()}</p><h2>{esc(t['vision_title'])}</h2><p class="lead-copy">{esc(t['vision'])}</p></div><ul class="vision-list">{points}</ul></section>
<section class="values-section section-wrap"><div class="section-heading"><div><p class="overline">04 / { "NOS REPÈRES" if locale == "fr" else "OUR VALUES" }</p><h2>{esc(t['values_title'])}</h2></div></div><div class="values-grid">{values}</div><p class="positioning-note">{esc(t['support'])}</p></section>'''


def products_content(locale):
    t = TEXT[locale]
    products = ''.join(pack(i + 1, p, locale) for i, p in enumerate(PRODUCTS[locale]))
    return f'''<section class="page-hero page-hero-products"><div class="page-hero-copy"><p class="eyebrow"><span class="eyebrow-line"></span>CHEF CUISTO · { "NOS PRODUITS" if locale == "fr" else "OUR PRODUCTS" }</p><h1>{esc(t['page_titles']['products'])}</h1><p class="hero-lede">{esc(t['page_desc']['products'])}</p></div><div class="page-hero-badge"><span>35</span><small>GRAMMES<br>DE SAVEUR</small></div></section>
<section class="product-detail section-wrap"><div class="product-detail-heading"><p class="overline">01 / { "LES MARINADES" if locale == "fr" else "THE MARINADES" }</p><h2>{esc(t['products_sub'])}</h2><p class="lead-copy">{esc(t['home_intro_body'])}</p></div><div class="product-grid product-grid-large">{products}</div><div class="mockup-disclaimer"><span class="disclaimer-icon">i</span><p><strong>{esc(t['mockup'])}.</strong> { "Les sachets illustrés sont des maquettes de présentation pour le site. Ils seront remplacés par les photographies des emballages définitifs après leur fabrication et le shooting produit." if locale == "fr" else "The sachets shown are presentation mockups for this website. They will be replaced with photographs of the final packaging after production and the product shoot." }</p></div></section>
<section class="quote-band"><span class="quote-mark">“</span><p>{esc(t['tagline'])}</p><span class="quote-origin">CHEF CUISTO FOOD · DOUALA</span></section>'''


def quality_content(locale):
    t = TEXT[locale]
    points = ''.join(f'<article class="quality-card"><span class="quality-card-number">0{i}</span><span class="quality-card-icon" aria-hidden="true">{ "✳" if i != 3 else "＋" }</span><h2>{esc(title)}</h2><p>{esc(desc)}</p></article>' for i, (title, desc) in enumerate(t['quality_points'], 1))
    return f'''<section class="page-hero page-hero-quality"><div class="page-hero-copy"><p class="eyebrow"><span class="eyebrow-line"></span>CHEF CUISTO FOOD · { "QUALITÉ & ENGAGEMENTS" if locale == "fr" else "QUALITY & COMMITMENTS" }</p><h1>{esc(t['page_titles']['quality'])}</h1><p class="hero-lede">{esc(t['page_desc']['quality'])}</p></div><div class="quality-seal" aria-hidden="true"><span>QUALITÉ</span><b>✳</b><small>{ "AVEC ATTENTION" if locale == "fr" else "WITH CARE" }</small></div></section>
<section class="quality-detail section-wrap"><div class="quality-lead"><p class="overline">01 / { "NOTRE APPROCHE" if locale == "fr" else "OUR APPROACH" }</p><h2>{esc(t['quality_intro'])}</h2><span class="gold-rule"></span></div><div class="quality-card-grid">{points}</div><aside class="haccp-note"><span class="note-symbol">!</span><div><strong>HACCP</strong><p>{esc(t['quality_note'])}</p><p class="note-clarifier">{ "Aucune certification n’est revendiquée." if locale == "fr" else "No certification is claimed." }</p></div></aside></section>
<section class="commitment-footer"><span class="overline">02 / { "AU QUOTIDIEN" if locale == "fr" else "EVERY DAY" }</span><h2>{esc(t['quality_mark'])}</h2><p>{esc(t['support'])}</p></section>'''


def recipes_content(locale):
    t = TEXT[locale]
    return f'''<section class="page-hero page-hero-recipes"><div class="page-hero-copy"><p class="eyebrow"><span class="eyebrow-line"></span>CHEF CUISTO · { "NOS RECETTES" if locale == "fr" else "OUR RECIPES" }</p><h1>{esc(t['page_titles']['recipes'])}</h1><p class="hero-lede">{esc(t['page_desc']['recipes'])}</p></div><div class="recipe-hero-mark">{ "À TABLE" if locale == "fr" else "LET'S EAT" }<span>✳</span></div></section>
<section class="recipes-detail section-wrap"><div class="section-heading"><div><p class="overline">01 / { "INSPIRATION CULINAIRE" if locale == "fr" else "COOKING INSPIRATION" }</p><h2>{esc(t['recipes_title'])}</h2><p class="section-subtitle">{esc(t['recipe_intro'])}</p></div></div>{recipe_tiles(locale)}<div class="recipe-editor-note"><span>✳</span><p>{esc(t['recipe_intro'])}</p></div></section>'''


def contact_content(locale):
    t = TEXT[locale]
    return f'''<section class="page-hero page-hero-contact"><div class="page-hero-copy"><p class="eyebrow"><span class="eyebrow-line"></span>CHEF CUISTO FOOD · { "CONTACT" if locale == "fr" else "CONTACT" }</p><h1>{esc(t['page_titles']['contact'])}</h1><p class="hero-lede">{esc(t['contact_intro'])}</p></div><div class="contact-coordinate" aria-hidden="true"><span>4°03′ N</span><i>·</i><span>9°42′ E</span></div></section>
<section class="contact-detail section-wrap"><div class="contact-location"><p class="overline">01 / {esc(t['location_label']).upper()}</p><span class="map-pin" aria-hidden="true">⌖</span><h2>{esc(t['location'])}</h2><p>{ "Cameroun" if locale == "fr" else "Cameroon" }</p><div class="map-art" aria-label="{esc(t['location'])}"><span class="map-grid"></span><span class="map-route"></span><span class="map-dot"></span><strong>DOUALA</strong><small>CAMEROUN · CAMEROON</small></div></div><div class="contact-options"><p class="overline">02 / { "RESTONS EN CONTACT" if locale == "fr" else "KEEP IN TOUCH" }</p><h2>{ "Parlons de vos projets, de vos idées et de vos saveurs préférées." if locale == "fr" else "Let's talk about your ideas, your projects and the flavours you love." }</h2><p>{esc(t['no_form'])}</p><div class="contact-pending"><span class="pending-dot"></span>{esc(t['contact_pending'])}</div><div class="contact-pending"><span class="pending-dot"></span>{esc(t['social_pending'])}</div></div></section>
<section class="contact-cta"><p class="overline">CHEF CUISTO FOOD</p><h2>{esc(t['cta_title'])}</h2><p>{esc(t['cta_body'])}</p><a class="button button-light" href="{esc(page_href(locale, 'products'))}">{esc(t['details'])}<span aria-hidden="true">↗</span></a></section>'''


def content(locale, key):
    if key == "home": return home_content(locale)
    if key == "about": return about_content(locale)
    if key == "products": return products_content(locale)
    if key == "quality": return quality_content(locale)
    if key == "recipes": return recipes_content(locale)
    return contact_content(locale)


def page_html(locale, item):
    t = TEXT[locale]
    key = item["key"]
    title = item["title_fr"] if locale == "fr" else item["title_en"]
    desc = item["desc_fr"] if locale == "fr" else item["desc_en"]
    lang = "fr" if locale == "fr" else "en"
    is_home = key == "home"
    body = content(locale, key)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#fbfaf7">
  <meta name="description" content="{esc(desc)}">
  <meta name="keywords" content="Chef Cuisto, Chef Cuisto Food, marinade camerounaise, cuisine camerounaise, épices, assaisonnement">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Chef Cuisto Food">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <title>{esc(title)}</title>
  <link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
  <link rel="stylesheet" href="/assets/styles.css">
  <script src="/assets/site.js" defer></script>
</head>
<body class="page-{key}{' is-home' if is_home else ''}">
  {header(locale, key)}
  <main id="contenu">{body}</main>
  {footer(locale)}
</body>
</html>'''


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copytree(ASSET_DIR, OUT / "assets")
    route_items = []
    for locale in ("fr", "en"):
        for item in PAGES:
            route = "/" + item[locale]
            folder = OUT / item[locale]
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "index.html").write_text(page_html(locale, item), encoding="utf-8")
            label = item["label_fr"] if locale == "fr" else item["label_en"]
            route_items.append({"path": route, "title": label})
    (OUT / "manus-routes.json").write_text(__import__("json").dumps({"routes": route_items}, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /manus-routes.json\n", encoding="utf-8")
    (OUT / "404.html").write_text('<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="robots" content="noindex"><title>Page introuvable — Chef Cuisto Food</title><body><main><h1>Cette page n’existe pas encore.</h1><p><a href="/">Retour à l’accueil de Chef Cuisto Food</a></p></main></body></html>', encoding="utf-8")
    print(f"Built {len(route_items)} localized pages into {OUT}")


if __name__ == "__main__":
    main()
