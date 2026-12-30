# -*- coding: utf-8 -*-
"""Builds the four static pages (EN/UA home and about) from one template.

Run: python3 _build/build.py
"""
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ADS=[
("01-tabasco","Tabasco","a drop of hot sauce as the head of a match","крапля гострого соусу замість голівки сірника","“One drop starts it.”"),
("02-nespresso","Nespresso","a cup of coffee tucked under a linen blanket","чашка кави, вкрита лляною ковдрою","“Sunrise is whenever you press the button.”"),
("03-barilla","Barilla","spaghetti wound into a ball of yarn with forks as knitting needles","спагеті, змотані в клубок, і виделки замість спиць","“Dinner keeps us close-knit.”"),
("04-la-roche-posay","La Roche-Posay","an umbrella drawn in sunscreen","парасолька, намальована сонцезахисним кремом","“Carry your own shade.”"),
("05-patagonia","Patagonia","a torn jacket mended with stitched mountains","порвана куртка, зашита стібками у формі гір","“Torn on the way up. Worn on the next.”"),
("06-ikea","IKEA","house keys on a ring with an Allen key","ключі від дому на кільці разом із шестигранником","“The first key to your new home.”"),
("07-duolingo","Duolingo","a pizza shaped like a speech bubble","піца у формі бульбашки з репліками","“Start with the important words.”"),
("08-headspace","Headspace","a pillow with a 99+ notification badge","подушка з бейджем сповіщень 99+","“Clear all before sleep.”"),
("09-figma","Figma","file names from final to NO_THIS_ONE","назви файлів від final до NO_THIS_ONE","“Or just send the link.”"),
("10-airbnb","Airbnb","a suitcase that looks like a front door","валіза, схожа на вхідні двері","“Home is where you unpack.”"),
("11-skillshare","Skillshare","three pencils worn down from long to short","три олівці, стерті від довгого до короткого","“Talent is mostly sharpening.”"),
("12-uber","Uber","an orange slice cut into a steering wheel on a glass of whiskey","скибочка апельсина у формі керма на склянці віскі","“Pick one. We’ll handle the other.”"),
]
STYLES=[
("01-korin","Корінь","a tooth sitting in a soft armchair","зуб, що сидить у м’якому кріслі","«Найстрашніше у нас — паркування.»"),
("02-wolfish","Wolfish","a scruffy dog licking its lips in a torn paper bag collar","кудлатий пес облизується, на шиї порваний паперовий пакет","“Ate it in 9 seconds. Then ate the bag.”"),
("03-sudochok","Судочок","five lunch boxes of home-style dinners","п’ять ланч-боксів із домашніми вечерями","«5 днів. 0 каструль.»"),
("04-tidy","Tidy","app-style cards with tax progress and savings","картки в стилі застосунку з прогресом податків і заощадженнями","“Your taxes are nearly done.”"),
("05-zalizo","Залізо","a man clapping chalk off his hands in black and white","чоловік обтрушує магнезію з рук, чорно-біле фото","«Січень мине. Сила залишиться.»"),
("06-tuesday","Tuesday Coffee Club","a grey supermarket coffee bag next to a fresh black one","сірий пакет кави із супермаркету поруч зі свіжим чорним","“Roasted Tuesday.”"),
("07-mavka","Мавка","a serum bottle on moss with fern and cucumber","флакон сироватки на моху з папороттю та огірком","«Склад, який легко прочитати вголос.»"),
("08-nul-1","NUL-1","a chrome sneaker floating in the air","хромований кросівок, що ніби ширяє в повітрі","“200 pairs. Never again.”"),
("09-naplichnyk","Наплічник","a retro illustration of a Lisbon street with a tram","ретро-ілюстрація лісабонської вулиці з трамваєм","«Понеділок почекає.»"),
("10-threshold","Threshold","a brick house with warm lit windows at dusk","цегляний будинок із теплим світлом у вікнах у сутінках","“You already pay a mortgage. Your landlord’s.”"),
("11-osichka","Осічка","a falling pink chart on a blue background","рожевий графік, що падає, на синьому тлі","«10 спікерів. 10 провалів.»"),
("12-keyframe","keyframe.school","a course timeline with colored blocks","таймлайн курсу з кольоровими блоками","“Static is a phase.”"),
]

SITE = "https://sophiekhasanova.github.io/"
EMAIL = "sophieekhasanova@gmail.com"
TELEGRAM = "https://t.me/kalvaaani"
LINKEDIN = "https://www.linkedin.com/in/sophiekhasanova/"
BEHANCE = "https://www.behance.net/sophiaaaa"
INSTAGRAM = "https://www.instagram.com/kedrinaaa/"
THREADS = "https://www.threads.com/@kedrinaaa"
DOU = "https://dou.ua/forums/topic/62926/"

PACKS = [
    dict(id="pack-brands", dir="brands", title={"en": "12 brands, one idea each", "uk": "12 брендів, по ідеї на кожен"}, ads=ADS, concept=True,
         url="https://www.behance.net/gallery/260398485/12-Brands-One-Idea-Each-Ad-Creatives",
         text={"en": "Twelve brands, one visual idea each: every product turned into a single image that tells the whole story.",
               "uk": "Дванадцять брендів — по одній візуальній ідеї на кожен: продукт, перетворений на один образ, який розповідає всю історію."}),
    dict(id="pack-styles", dir="styles", title={"en": "12 ads, 12 styles", "uk": "12 креативів, 12 стилів"}, ads=STYLES, concept=False,
         url="https://www.behance.net/gallery/260401781/12-Ads-12-Styles-Ad-Creatives-Art-Direction",
         text={"en": "Twelve brands, each in its own art direction: from a dental clinic to a sneaker drop.",
               "uk": "Дванадцять брендів, кожен у власній арт-дирекції: від стоматологічної клініки до релізу кросівок."}),
]

T = {
    "en": dict(
        lang="en", other="uk", prefix="", name="Sophia Khasanova",
        locale="en_US",
        title="Sophia Khasanova | Product and UI/UX Designer Portfolio",
        about_title="About Sophia Khasanova | Product and UI/UX Designer",
        desc="Portfolio of Sophia Khasanova, product and UI/UX designer from Kyiv: web and mobile interfaces, landing pages and ad creatives. Open to remote roles.",
        about_desc="Sophia Khasanova designs web and mobile interfaces in Figma and builds them into working sites. Background, skills, process and tools.",
        og_alt="Sophia Khasanova portfolio: headline and covers of her work",
        job="Product and UI/UX Designer",
        skip="Skip to content", nav=["Work", "Creatives", "Writing", "About"], say_hi="Say hi",
        switch_label="Українська версія",
        h1="I design interfaces and ad creatives, then build them into working websites.",
        status="Open to remote full-time roles and freelance",
        see_work="See my work", write_tg="Write on Telegram", view_case="View case",
        desk_label="A few pieces of my work. Drag them around or open one",
        hint="Drag the cards around",
        energy_week="Energy this week", energy_unit="kWh", energy_days=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        work="Work",
        cases=[
            dict(img="shliuz.jpg", url="https://www.behance.net/gallery/260376611/shljuz-landing-page-for-a-survival-party-game",
                 title='Shliuz <span lang="uk">(Шлюз)</span>', kind="Landing page, live site",
                 text="A landing page for a survival party game where the group votes on who gets into the shelter.",
                 alt="Shliuz landing page cover: a steel shelter door half open onto a ruined city"),
            dict(img="archive-001.jpg", url="https://www.behance.net/gallery/258970425/ARCHIVE-001-Website-for-a-Collection-of-Rare-Objects",
                 title="Archive 001", kind="Web design, interaction",
                 text="A website for a collection of rare objects that reads like a museum catalogue.",
                 alt="Archive 001 website cover: a reel-to-reel tape recorder on black under a serif title"),
            dict(img=None, url="https://www.behance.net/gallery/240399627/Energy-Management-Platform-UIUX-Design",
                 title="Energy Management Platform", kind="UI/UX design, web and mobile",
                 text="Turns complex energy data into dashboards you can read at a glance.",
                 alt="Illustration of an energy dashboard with a weekly bar chart"),
        ],
        more_title="More on Behance",
        creatives="Ad creatives",
        concept_note="Some of the ads are concept work and were not commissioned by the brands.", on_behance="Behance", open_pack="Open “{}” on Behance",
        close="Close", prev="Previous", next="Next",
        alt_ad=lambda b, en, uk, q, c: f"{b} {'concept ' if c else ''}ad: {en}. {q}",
        writing="Writing",
        article_title="Navigator without GPS: how to design an interface when geolocation lies",
        article_meta="DOU, October 2026, in Ukrainian",
        article_text="LOST is a free navigator for drivers in Ukraine, where GPS often jumps or drops out. I break down how its interface keeps drivers on track anyway.",
        read="Read on DOU",
        building="Currently building",
        game_tagline="Her father became content. His killer became a legend. Now he’s come for her.",
        game_text="A pixel-art psychological horror visual novel with choices, about three weeks of night shifts at The Owl bar. I draw, write and develop it myself.",
        game_status="Coming soon",
        game_alt="Day or Night key art: two pixel-art girls under the game title",
        about="About",
        about_text="My main focus is UI/UX and product design. I also make ad creatives and social media content, including for LOST, a navigator app for Ukrainian drivers. I believe good design is about how something works and what it makes people feel, not only how it looks.",
        more_about="More about me",
        contact_h="Let’s work together",
        contact_text="I’m open to remote full-time roles in product, UI/UX and creative design, and to freelance projects. Tell me about your idea, and I’ll get back to you.",
        copy="Copy", copied="Copied",
        tagline="Interfaces, ad creatives and the occasional game.",
        top="Back to top", based="Based in Ukraine, working remotely",
        # about page
        a_h1="Hi, I’m Sophia,<br>a product designer.",
        a_lead="I love turning ideas into things people can actually use. My main focus is UI/UX and product design, but I also enjoy working with visuals, creative concepts and digital experiences.",
        a_status="Open to work. Based in Ukraine, working remotely.",
        a_photo_alt="Portrait of Sophia Khasanova",
        a_bg="My background",
        a_bg_rows=[("Education", "Marketing", "It taught me to start every project with the user and the business goal."),
                   ("Education", "Graphic and UI/UX design", "I studied graphic design first, then UI/UX and product design."),
                   ("Experience", "Graphic design", "Logos, posters, business cards, social media visuals and ad creatives."),
                   ("Now", "Product and UI/UX design", "User flows, interfaces and design systems in Figma, with working versions built in Claude Code.")],
        a_do="What I do",
        a_do_cols=[("Product & UI/UX", "Clear, user-friendly interfaces for web and mobile products.", ["User flows and wireframes", "Web and mobile interfaces", "Design systems and UI kits", "Landing pages"]),
                   ("Design to code", "I turn my Figma designs into working prototypes and websites.", ["Working prototypes with Claude Code", "Websites in Webflow and Framer", "Checking every screen before launch"]),
                   ("Creatives & content", "Graphic design, ad creatives and social media content for brands.", ["Ad creatives for social media", "Post and Stories templates", "Content plans", "Reels edited in CapCut"])],
        a_how="How I work",
        a_how_steps=[("Understand", "I start with people: who they are, what they need and what gets in their way."),
                     ("Sketch", "Quick flows and wireframes to explore ideas before polishing anything."),
                     ("Design", "Clean interfaces and components in Figma, tested with real content."),
                     ("Build", "A working version with Claude Code or Webflow, which I test and keep improving.")],
        a_tools="Tools", a_tools_list="Figma, Claude Code, Webflow, Framer, CapCut, Unity",
        a_off="Off the clock",
        a_off_items=[("Gaming", "I spend a lot of time playing games. I’m drawn to their worlds, visual styles, interfaces and storytelling."),
                     ("Game development", "I’m working on my own horror game, exploring game design, storytelling and development along the way."),
                     ("Making Shliuz", "A survival party game we’re making as a team: the shelter fits only half the players, and a vote decides who stays outside."),
                     ("Creative experiments", "I enjoy trying new tools, exploring different creative ideas and making things just because I can.")],
    ),
    "uk": dict(
        lang="uk", other="en", prefix="../", name="Софія Хасанова",
        locale="uk_UA",
        title="Софія Хасанова | Портфоліо продуктової та UI/UX-дизайнерки",
        about_title="Про Софію Хасанову | Продуктова та UI/UX-дизайнерка",
        desc="Портфоліо Софії Хасанової, продуктової та UI/UX-дизайнерки з Києва: веб- і мобільні інтерфейси, лендинги та рекламні креативи. Відкрита до віддаленої роботи.",
        about_desc="Софія Хасанова проєктує веб- і мобільні інтерфейси у Figma та збирає з них робочі сайти. Досвід, навички, процес та інструменти.",
        og_alt="Портфоліо Софії Хасанової: заголовок і обкладинки робіт",
        job="Продуктова та UI/UX-дизайнерка",
        skip="Перейти до змісту", nav=["Роботи", "Креативи", "Статті", "Про мене"], say_hi="Написати",
        switch_label="English version",
        h1="Проєктую інтерфейси й рекламні креативи, а потім збираю їх у робочі сайти.",
        status="Відкрита до віддаленої роботи на повний день і фрилансу",
        see_work="Мої роботи", write_tg="Написати в Telegram", view_case="Дивитися кейс",
        desk_label="Кілька моїх робіт. Їх можна пересувати або відкрити",
        hint="Картки можна перетягувати",
        energy_week="Енергія за тиждень", energy_unit="кВт·год", energy_days=["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Нд"],
        work="Роботи",
        cases=[
            dict(img="shliuz.jpg", url="https://www.behance.net/gallery/260376611/shljuz-landing-page-for-a-survival-party-game",
                 title="Шлюз", kind="Лендинг, живий сайт",
                 text="Лендинг для гри на виживання, де компанія голосує, хто потрапить до сховища.",
                 alt="Обкладинка лендингу «Шлюз»: напіввідчинені сталеві двері сховища, за ними зруйноване місто"),
            dict(img="archive-001.jpg", url="https://www.behance.net/gallery/258970425/ARCHIVE-001-Website-for-a-Collection-of-Rare-Objects",
                 title="Archive 001", kind="Вебдизайн, інтерактив",
                 text="Сайт для колекції рідкісних речей, який гортаєш, наче музейний каталог.",
                 alt="Обкладинка сайту Archive 001: котушковий магнітофон на чорному тлі під назвою із засічками"),
            dict(img=None, url="https://www.behance.net/gallery/240399627/Energy-Management-Platform-UIUX-Design",
                 title="Energy Management Platform", kind="UI/UX-дизайн, веб і мобільна версія",
                 text="Перетворює складні дані про енергоспоживання на дашборди, зрозумілі з першого погляду.",
                 alt="Ілюстрація енергетичного дашборду з тижневою діаграмою"),
        ],
        more_title="Ще на Behance",
        creatives="Рекламні креативи",
        concept_note="Частина креативів — концепти, вони не створювалися на замовлення брендів.", on_behance="Behance", open_pack="Відкрити «{}» на Behance",
        close="Закрити", prev="Попередній", next="Наступний",
        alt_ad=lambda b, en, uk, q, c: f"{'Концепт-реклама' if c else 'Реклама'} {b}: {uk}. {q}",
        writing="Статті",
        article_title="Навігатор без GPS: як проєктувати інтерфейс, коли геолокація бреше",
        article_meta="DOU, жовтень 2026, українською",
        article_text="LOST — безкоштовний навігатор для водіїв в Україні, де GPS часто стрибає або зникає. Розбираю, як його інтерфейс усе одно тримає людей на маршруті.",
        read="Читати на DOU",
        building="Зараз створюю",
        game_tagline="Її батько став контентом. Його вбивця — легендою. Тепер він прийшов по неї.",
        game_text="Піксельна психологічна хорор-новела з вибором — про три тижні нічних змін у барі The Owl. Малюю, пишу й розробляю її сама.",
        game_status="Скоро",
        game_alt="Арт гри Day or Night: дві піксельні дівчини під назвою гри",
        about="Про мене",
        about_text="Мій головний фокус — UI/UX і продуктовий дизайн. А ще створюю рекламні креативи й контент для соцмереж, зокрема для LOST — навігатора для українських водіїв. Я вірю, що хороший дизайн — це про те, як річ працює і що люди при цьому відчувають, а не лише про те, як вона виглядає.",
        more_about="Більше про мене",
        contact_h="Попрацюймо разом",
        contact_text="Я відкрита до віддаленої роботи на повний день у продуктовому, UI/UX та креативному дизайні, а також до фриланс-проєктів. Розкажіть про свою ідею, і я вам відповім.",
        copy="Копіювати", copied="Скопійовано",
        tagline="Інтерфейси, рекламні креативи й часом ігри.",
        top="Нагору", based="Живу в Україні, працюю віддалено",
        a_h1="Привіт, я Софія,<br>продуктова дизайнерка.",
        a_lead="Люблю перетворювати ідеї на речі, якими люди справді користуються. Мій головний фокус — UI/UX і продуктовий дизайн, але я також люблю працювати з візуалом, креативними концепціями та цифровими продуктами.",
        a_status="Відкрита до пропозицій. Живу в Україні, працюю віддалено.",
        a_photo_alt="Портрет Софії Хасанової",
        a_bg="Мій шлях",
        a_bg_rows=[("Освіта", "Маркетинг", "Навчив мене починати кожен проєкт із користувача й цілі бізнесу."),
                   ("Освіта", "Графічний та UI/UX-дизайн", "Спершу вивчала графічний дизайн, потім — UI/UX і продуктовий."),
                   ("Досвід", "Графічний дизайн", "Логотипи, постери, візитівки, візуали для соцмереж і рекламні креативи."),
                   ("Зараз", "Продуктовий та UI/UX-дизайн", "Юзер-флоу, інтерфейси й дизайн-системи у Figma, а робочі версії збираю в Claude Code.")],
        a_do="Що я роблю",
        a_do_cols=[("Продукт і UI/UX", "Зрозумілі та зручні інтерфейси для веб- і мобільних продуктів.", ["Юзер-флоу та вайрфрейми", "Веб- і мобільні інтерфейси", "Дизайн-системи та UI-кіти", "Лендинги"]),
                   ("Від дизайну до коду", "Перетворюю свої макети з Figma на робочі прототипи й сайти.", ["Робочі прототипи з Claude Code", "Сайти у Webflow та Framer", "Перевірка кожного екрана перед запуском"]),
                   ("Креативи й контент", "Графічний дизайн, рекламні креативи й контент для соцмереж брендів.", ["Рекламні креативи для соцмереж", "Шаблони постів і сторіс", "Контент-плани", "Монтаж Reels у CapCut"])],
        a_how="Як я працюю",
        a_how_steps=[("Розібратися", "Починаю з людей: хто вони, що їм потрібно і що їм заважає."),
                     ("Накидати", "Швидкі флоу та вайрфрейми, щоб перевірити ідеї, перш ніж щось шліфувати."),
                     ("Спроєктувати", "Чисті інтерфейси та компоненти у Figma, перевірені на реальному контенті."),
                     ("Зібрати", "Робоча версія в Claude Code або Webflow, яку я тестую й постійно покращую.")],
        a_tools="Інструменти", a_tools_list="Figma, Claude Code, Webflow, Framer, CapCut, Unity",
        a_off="Поза роботою",
        a_off_items=[("Ігри", "Багато граю. Мене завжди тягне до ігрових світів, візуального стилю, інтерфейсів і сторітелінгу."),
                     ("Розробка ігор", "Роблю власну хорор-гру й паралельно розбираюся в геймдизайні, сторітелінгу та розробці."),
                     ("Розробка «Шлюзу»", "Робимо командою паті-гру про виживання: у сховище вміщається лише половина гравців, а хто лишиться зовні, вирішує голосування."),
                     ("Креативні експерименти", "Люблю пробувати нові інструменти, гратися з різними ідеями й робити щось просто тому, що можу.")],
    ),
}

VERSION = "25"

ENERGY = """<div class="energy" role="img" aria-label="{alt}">
<div class="energy-card">
<div class="energy-head"><span><small>{week}</small><b>126 {unit}</b></span><em>−12%</em></div>
<div class="energy-bars"><i style="height:45%"></i><i style="height:68%"></i><i style="height:52%"></i><i class="on" style="height:92%"></i><i style="height:60%"></i><i style="height:76%"></i><i style="height:40%"></i></div>
<div class="energy-days">{days}</div>
</div>
</div>"""

ICON_X = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
ICON_L = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>'
ICON_R = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18l6-6-6-6"/></svg>'


def person(t):
    data = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": t["name"],
        "jobTitle": t["job"],
        "url": SITE,
        "image": SITE + "assets/sophia.jpg",
        "email": "mailto:" + EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": "Kyiv", "addressCountry": "UA"},
        "knowsAbout": ["UI/UX design", "Product design", "Web design", "Landing pages", "Ad creatives", "Figma"],
        "sameAs": [LINKEDIN, BEHANCE, INSTAGRAM, THREADS, TELEGRAM],
    }
    return json.dumps(data, ensure_ascii=False)


def head(t, page, depth):
    up = "../" * depth
    path = "" if page == "home" else "about/"
    here = SITE + ("" if t["lang"] == "en" else "ua/") + path
    en_url, uk_url = SITE + path, SITE + "ua/" + path
    title = t["title"] if page == "home" else t["about_title"]
    desc = t["desc"] if page == "home" else t["about_desc"]
    other_locale = "uk_UA" if t["lang"] == "en" else "en_US"
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="{t['name']}">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="uk" href="{uk_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="{'website' if page == 'home' else 'profile'}">
<meta property="og:site_name" content="{t['name']}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:locale:alternate" content="{other_locale}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t['og_alt']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}assets/og.png">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="{up}assets/favicon.svg?v={VERSION}" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<link rel="preload" href="{up}assets/fonts/commissioner-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}css/style.css?v={VERSION}">
<script type="application/ld+json">{person(t)}</script>
</head>
<body>
<a class="skip-link" href="#content">{t['skip']}</a>
"""


def header(t, page, depth):
    home_href = "./" if page == "home" else "../"
    anchors = ["#work", "#creatives", "#writing", "#about"]
    links = []
    for label, a in zip(t["nav"], anchors):
        if a == "#about" and page == "about":
            links.append(f'<a href="#top" aria-current="page">{label}</a>')
        elif a == "#about":
            links.append(f'<a href="about/">{label}</a>')
        else:
            links.append(f'<a href="{"" if page == "home" else "../"}{a}">{label}</a>')
    # language switch: same page in the other language
    if t["lang"] == "en":
        other = ("ua/" if page == "home" else "../ua/about/")
    else:
        other = ("../" if page == "home" else "../../about/")
    is_ua = " is-ua" if t["lang"] == "uk" else ""
    other_lang = "uk" if t["lang"] == "en" else "en"
    return f"""<header class="hdr" id="top">
<a class="brand" href="{home_href}">{t['name']}</a>
<nav class="nav" aria-label="Main">
{chr(10).join(links)}
</nav>
<a class="lang{is_ua}" href="{other}" hreflang="{other_lang}" lang="{other_lang}" aria-label="{t['switch_label']}"><span>EN</span><span>UA</span></a>
<a class="btn btn-outline hcta" href="#contact">{t['say_hi']}</a>
</header>
"""


def contact(t):
    return f"""<section class="section contact" id="contact">
<div class="wrap">
<div class="contact-box">
<div>
<h2 class="h2">{t['contact_h']}</h2>
<p class="contact-text">{t['contact_text']}</p>
</div>
<div class="contact-links">
<a class="btn btn-primary" href="{TELEGRAM}" target="_blank" rel="noopener">{t['write_tg']}</a>
<div class="contact-row">
<a class="contact-mail" href="mailto:{EMAIL}">{EMAIL}</a>
<button class="btn btn-quiet" type="button" data-copy="{EMAIL}" data-copied="{t['copied']}">{t['copy']}</button>
</div>
</div>
</div>
</div>
</section>
"""


def footer(t):
    return f"""<footer class="footer">
<div class="wrap footer-inner">
<p class="footer-tag">{t['tagline']}</p>
<nav class="footer-links" aria-label="Social">
<a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
<a href="{BEHANCE}" target="_blank" rel="noopener">Behance</a>
<a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
<a href="{THREADS}" target="_blank" rel="noopener">Threads</a>
<a href="{TELEGRAM}" target="_blank" rel="noopener">Telegram</a>
</nav>
<p class="footer-meta"><span>© 2026 {t['name']}</span><span>{t['based']}</span><a href="#top">{t['top']}</a></p>
</div>
</footer>
"""


def end(depth):
    up = "../" * depth
    return (f'<script data-goatcounter="https://sophiekhasanova.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>\n'
            f'<script src="{up}js/main.js?v={VERSION}"></script>\n</body>\n</html>\n')


def sheet(t, p, up):
    ads = p["ads"]
    alt = lambda a: t["alt_ad"](a[1], a[2], a[3], a[4], p["concept"])
    slides = "\n".join(
        f'<figure class="sheet-slide"><img src="{up}assets/creatives/{p["dir"]}/{a[0]}.jpg" width="1080" height="1350" alt="{alt(a)}" loading="lazy" decoding="async"><figcaption>{a[1]}</figcaption></figure>'
        for a in ads)
    return f"""<dialog class="sheet" id="{p['id']}" aria-labelledby="{p['id']}-title">
<div class="sheet-head">
<span class="sheet-title" id="{p['id']}-title">{p['title'][t['lang']]}</span>
<span class="sheet-count" aria-live="polite">1 / {len(ads)}</span>
<button class="sheet-btn sheet-close" type="button" aria-label="{t['close']}">{ICON_X}</button>
</div>
<div class="sheet-track" tabindex="0">
{slides}
</div>
<div class="sheet-nav">
<button class="sheet-btn sheet-prev" type="button" aria-label="{t['prev']}">{ICON_L}</button>
<a class="sheet-link" href="{p['url']}" target="_blank" rel="noopener" aria-label="{t['open_pack'].format(p['title'][t['lang']])}">{t['on_behance']}</a>
<button class="sheet-btn sheet-next" type="button" aria-label="{t['next']}">{ICON_R}</button>
</div>
</dialog>"""


def home(t, depth):
    up = "../" * depth
    a = f"{up}assets/"
    c = t["cases"]
    p1, p2 = PACKS
    alt_of = lambda p, ad: t["alt_ad"](ad[1], ad[2], ad[3], ad[4], p["concept"])

    # hero desk: covers and ads scattered around the headline, draggable
    def ad_card(p, i, n):
        ad = p["ads"][i]
        return (f'<button class="card card-{n} card-ad" type="button" data-open="{p["id"]}" data-index="{i}">'
                f'<img src="{a}creatives/{p["dir"]}/{ad[0]}-sm.jpg" width="480" height="600" alt="{alt_of(p, ad)}" draggable="false"></button>')

    def cover_card(x, img, n, extra=""):
        return (f'<a class="card card-{n}" href="{x["url"]}" target="_blank" rel="noopener" draggable="false">'
                f'<img src="{a}work/{img}" width="808" height="632" alt="{x["alt"]}" draggable="false"{extra}></a>')

    desk = [
        cover_card(c[0], "shliuz.jpg", 1, ' fetchpriority="high"'),
        ad_card(p1, 0, 2),
        cover_card(c[1], "archive-001.jpg", 3),
        ad_card(p1, 6, 4),
        ad_card(p2, 1, 5),
        ad_card(p2, 7, 6),
    ]

    def case(x):
        visual = (f'<img src="{a}work/{x["img"]}" width="808" height="632" alt="{x["alt"]}" loading="lazy" decoding="async">'
                  if x["img"] else ENERGY.format(alt=x["alt"], week=t["energy_week"], unit=t["energy_unit"], days="".join(f"<span>{d}</span>" for d in t["energy_days"])))
        return f"""<a class="case" href="{x['url']}" target="_blank" rel="noopener">
<div class="case-visual">{visual}</div>
<div class="case-body">
<p class="meta">{x['kind']}</p>
<h3 class="h3">{x['title']}</h3>
<p class="case-text">{x['text']}</p>
<span class="case-go">{t['view_case']}</span>
</div>
</a>"""

    def pack(p):
        thumbs = "\n".join(
            f'<button class="line-item" type="button" data-open="{p["id"]}" data-index="{i}"><img src="{a}creatives/{p["dir"]}/{ad[0]}-sm.jpg" width="480" height="600" alt="{alt_of(p, ad)}" loading="lazy" decoding="async"></button>'
            for i, ad in enumerate(p["ads"]))
        return f"""<div class="pack">
<div class="pack-head">
<h3 class="pack-title">{p['title'][t['lang']]}</h3>
<p class="pack-text">{p['text'][t['lang']]}</p>
<a class="text-link" href="{p['url']}" target="_blank" rel="noopener" aria-label="{t['open_pack'].format(p['title'][t['lang']])}">{t['on_behance']}</a>
</div>
<div class="line">
{thumbs}
</div>
{sheet(t, p, up)}
</div>"""

    return f"""<main id="content">
<section class="hero">
<div class="desk" role="group" aria-label="{t['desk_label']}">
{chr(10).join(desk)}
</div>
<div class="wrap hero-text">
<p class="status"><i aria-hidden="true"></i>{t['status']}</p>
<h1 class="display">{t['h1']}</h1>
<div class="hero-actions">
<a class="btn btn-primary" href="#work">{t['see_work']}</a>
<a class="btn btn-outline" href="{TELEGRAM}" target="_blank" rel="noopener">{t['write_tg']}</a>
</div>
<p class="desk-hint" aria-hidden="true">{t['hint']}</p>
</div>
</section>

<section class="section" id="work">
<div class="wrap">
<div class="section-head">
<h2 class="h2">{t['work']}</h2>
</div>
<div class="cases">
{case(c[0])}
{case(c[1])}
{case(c[2])}
</div>
<a class="btn btn-outline more" href="{BEHANCE}" target="_blank" rel="noopener">{t['more_title']}</a>
</div>
</section>

<section class="section" id="creatives">
<div class="wrap">
<div class="section-head">
<h2 class="h2">{t['creatives']}</h2>
<p class="note">{t['concept_note']}</p>
</div>
{pack(p1)}
{pack(p2)}
</div>
</section>

<section class="section">
<div class="wrap duo">
<article id="writing" class="tile">
<h2 class="label">{t['writing']}</h2>
<h3 class="h3"><a href="{DOU}" target="_blank" rel="noopener">{t['article_title']}</a></h3>
<p class="case-text">{t['article_text']}</p>
<p class="meta">{t['article_meta']}</p>
<a class="text-link" href="{DOU}" target="_blank" rel="noopener">{t['read']}</a>
</article>
<article class="tile game">
<img src="{a}day-or-night.png" width="760" height="760" alt="{t['game_alt']}" loading="lazy" decoding="async">
<div>
<h2 class="label">{t['building']}</h2>
<h3 class="h3">Day or Night</h3>
<p class="game-tag">{t['game_tagline']}</p>
<p class="case-text">{t['game_text']}</p>
<p class="meta">{t['game_status']}</p>
</div>
</article>
</div>
</section>

<section class="section about-short" id="about">
<div class="wrap about-short-inner">
<img src="{a}sophia.jpg" width="600" height="750" alt="{t['a_photo_alt']}" loading="lazy" decoding="async">
<div>
<h2 class="label">{t['about']}</h2>
<p class="about-text">{t['about_text']}</p>
<a class="text-link" href="about/">{t['more_about']}</a>
</div>
</div>
</section>

{contact(t)}
</main>
"""


def about(t, depth):
    up = "../" * depth
    bg = "\n".join(f'<li><span class="meta">{k}</span><h3 class="h3">{h}</h3><p class="case-text">{d}</p></li>' for k, h, d in t["a_bg_rows"])
    cols = "\n".join(
        f'<div class="tile"><h3 class="h3">{h}</h3><p class="case-text">{d}</p><ul class="list">{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
        for h, d, items in t["a_do_cols"])
    steps = "\n".join(f'<li><h3 class="h3">{h}</h3><p class="case-text">{d}</p></li>' for h, d in t["a_how_steps"])
    tools = "\n".join(f"<li>{x}</li>" for x in t["a_tools_list"].split(", "))
    off = "\n".join(f'<div class="tile"><h3 class="h3">{h}</h3><p class="case-text">{d}</p></div>' for h, d in t["a_off_items"])

    def part(title, inner):
        return f"""<section class="section">
<div class="wrap">
<div class="section-head"><h2 class="h2">{title}</h2></div>
{inner}
</div>
</section>
"""

    return f"""<main id="content">
<section class="about-hero">
<div class="wrap about-hero-inner">
<div class="about-hero-text">
<p class="status"><i aria-hidden="true"></i>{t['a_status']}</p>
<h1 class="display">{t['a_h1']}</h1>
<p class="lead">{t['a_lead']}</p>
<div class="hero-actions">
<a class="btn btn-primary" href="{TELEGRAM}" target="_blank" rel="noopener">{t['write_tg']}</a>
<a class="btn btn-outline" href="../#work">{t['see_work']}</a>
</div>
</div>
<img class="portrait" src="{up}assets/sophia.jpg" width="600" height="750" alt="{t['a_photo_alt']}">
</div>
</section>

{part(t['a_bg'], f'<ol class="rows">{chr(10)}{bg}{chr(10)}</ol>')}
{part(t['a_do'], f'<div class="cols">{chr(10)}{cols}{chr(10)}</div>')}
{part(t['a_how'], f'<ol class="steps">{chr(10)}{steps}{chr(10)}</ol>')}
{part(t['a_tools'], f'<ul class="chips">{chr(10)}{tools}{chr(10)}</ul>')}
{part(t['a_off'], f'<div class="cols cols-2">{chr(10)}{off}{chr(10)}</div>')}
{contact(t)}
</main>
"""


def extras():
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    urls = []
    for path in ["", "about/"]:
        for loc in [SITE + path, SITE + "ua/" + path]:
            urls.append(f"""<url>
<loc>{loc}</loc>
<lastmod>{date.today().isoformat()}</lastmod>
<xhtml:link rel="alternate" hreflang="en" href="{SITE + path}"/>
<xhtml:link rel="alternate" hreflang="uk" href="{SITE + 'ua/' + path}"/>
<xhtml:link rel="alternate" hreflang="x-default" href="{SITE + path}"/>
</url>""")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "404.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Sophia Khasanova</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/assets/favicon.svg?v={VERSION}" type="image/svg+xml">
<link rel="stylesheet" href="/css/style.css?v={VERSION}">
</head>
<body>
<main class="wrap notfound">
<p class="status"><i aria-hidden="true"></i>404</p>
<h1 class="display">This page doesn’t exist. The rest of the site does.</h1>
<a class="btn btn-primary" href="/">Go to the home page</a>
</main>
</body>
</html>
""", encoding="utf-8")


def build():
    for lang, base in [("en", ROOT), ("uk", ROOT / "ua")]:
        t = T[lang]
        d0 = 0 if lang == "en" else 1
        pages = [("home", base / "index.html", d0), ("about", base / "about" / "index.html", d0 + 1)]
        for page, path, depth in pages:
            body = home(t, depth) if page == "home" else about(t, depth)
            html = head(t, page, depth) + header(t, page, depth) + body + footer(t) + end(depth)
            if page == "about":
                html = html.replace('href="about/"', 'href="#top"')
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(html, encoding="utf-8")
            print("wrote", path.relative_to(ROOT))
    extras()


if __name__ == "__main__":
    build()
