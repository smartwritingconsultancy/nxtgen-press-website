"""Arabic pages (right to left) for visitors from the UAE. build.py calls pages() and writes the result with the rest.
Role pages, About, the starter kit and the policies are in English only; links to them say so (بالإنجليزية).
Forms reuse the English forms' names, field names and option values, so Netlify keeps one list for each form.
When a service, fee or programme changes in build.py, change it here too."""

EN = ' <span class="opt">(بالإنجليزية)</span>'

# English page -> its Arabic page. Other English pages link to ar.html.
PAIRS = {
    "index.html": "ar.html", "consulting.html": "ar-consulting.html", "programmes.html": "ar-programmes.html",
    "workshops.html": "ar-workshops.html", "partner-with-us.html": "ar-partner.html", "contact.html": "ar-contact.html",
}

NAV = [("ar.html", "الرئيسية"), ("ar-consulting.html", "الاستشارات"), ("ar-programmes.html", "التدريب"),
       ("ar-workshops.html", "ورش العمل"), ("ar-partner.html", "كن شريكًا لنا"), ("ar-contact.html", "اتصل بنا")]

SERVICES = [
    ("target", "استراتيجية الذكاء الاصطناعي والجاهزية", "نحدد أين يفيدك الذكاء الاصطناعي، ونراجع البيانات والمهارات، ونضع خطة عملية."),
    ("spark", "اكتشاف حالات الاستخدام", "ورش عمل مع فرقك لحصر حالات الاستخدام وتقييمها واختيار ما يستحق التنفيذ."),
    ("rocket", "النماذج الأولية وإثبات الفكرة", "نماذج أولية تعمل خلال أسابيع، مبنية على بياناتك وأدواتك."),
    ("flow", "أتمتة سير العمل بالوكلاء الأذكياء", "وكلاء ذكاء اصطناعي وأنظمة متعددة الوكلاء تنجز الأعمال متعددة الخطوات، مع مراجعة بشرية."),
    ("box", "تطوير منتجات الذكاء الاصطناعي", "من الفكرة إلى الإطلاق: التصميم والبناء والتقييم والتحسين."),
    ("users", "مهندسون يعملون مع فريقك", "مهندسون يعملون إلى جانب فريقك لتشغيل الذكاء الاصطناعي في أنظمتك الفعلية."),
    ("chat", "روبوتات المحادثة والمساعدات المعرفية", "مساعدات تجيب من مستنداتك أو سياساتك أو موادك التعليمية."),
    ("shield", "الاستخدام المسؤول والحوكمة", "سياسات وفحوص للمخاطر وإرشادات لاستخدام آمن وعادل للذكاء الاصطناعي."),
]
DIGITAL = [
    ("rocket", "تخطيط الشركات الناشئة ودعمها", "لشركات الذكاء الاصطناعي الناشئة وغيرها من الشركات الجديدة: اختبار الفكرة، وخطة العمل، واختيار أدوات الذكاء الاصطناعي، والنسخة الأولى من المنتج، وإعداد الموقع والتسويق."),
    ("code", "تصميم المواقع وصيانتها", "مواقع للشركات والمعاهد، نصممها ونبنيها ونحافظ على تحديثها."),
    ("megaphone", "استراتيجيات التسويق بالوكلاء الأذكياء", "خطط تسويق للشركات والمعاهد، يساعد في تنفيذها وكلاء ذكاء اصطناعي."),
    ("cap", "أدلة المختبرات والمحتوى التدريبي", "أدلة مختبرات وعروض وتمارين ومواد تعليمية نعدّها لبرنامجك."),
    ("spark", "محتوى التواصل الاجتماعي وفيديوهات الذكاء الاصطناعي", "منشورات وتصاميم وفيديوهات مُعدّة بالذكاء الاصطناعي لصفحاتك."),
    ("chart", "زيادة المتابعين على وسائل التواصل الاجتماعي", "نمو طبيعي على لينكدإن وإنستغرام وفيسبوك ويوتيوب وغيرها، من خلال محتوى منتظم وتفاعل مستمر."),
]
# id, icon and order follow PROGRAMMES in build.py
PROGRAMMES = [
    ("prompt", "spark", "هندسة الأوامر مع الذكاء الاصطناعي التوليدي", "من المبتدئ إلى المتوسط", "الجميع، ولا حاجة إلى البرمجة",
     "احصل على نتائج موثوقة ومفيدة من ChatGPT وClaude وGemini وCopilot في الدراسة والتدريس والعمل اليومي.", "مكتبة أوامر شخصية مجرّبة لعملك أو تخصصك."),
    ("agentic", "agent", "الوكلاء الأذكياء (Agentic AI)", "متوسط", "طلاب الهندسة والمطورون والفرق التقنية، مع مسار بلا برمجة للمديرين",
     "ابنِ وكلاء ذكاء اصطناعي يخططون ويستخدمون الأدوات وينجزون مهام متعددة الخطوات.", "وكيل يعمل ويمكنك عرضه، مع ملاحظات تصميمه."),
    ("multiagent", "nodes", "الأنظمة متعددة الوكلاء", "متقدم", "طلاب السنة النهائية في الهندسة والمطورون وفرق الذكاء الاصطناعي",
     "صمّم أنظمة يتعاون فيها عدة وكلاء متخصصين، واجعلها موثوقة للاستخدام الفعلي.", "مشروع متعدد الوكلاء لملف أعمالك أو لفريقك."),
    ("fde", "rocket", "هندسة النشر الميداني (Forward Deployed Engineering)", "متقدم", "المهندسون العاملون وطلاب السنة النهائية في الهندسة",
     "تعلّم الدور الذي ينقل الذكاء الاصطناعي من عرض تجريبي إلى نظام يعمل داخل شركة العميل.", "تجربة مشروع كامل على نمط مشاريع العملاء."),
    ("aieng", "code", "هندسة الذكاء الاصطناعي", "من المتوسط إلى المتقدم", "طلاب الهندسة ومطورو البرمجيات وأعضاء هيئة التدريس",
     "المهارات الهندسية وراء تطبيقات الذكاء الاصطناعي الحديثة: البناء والاختبار والنشر والتشغيل.", "تطبيق ذكاء اصطناعي منشور مع اختبارات ومراقبة."),
    ("product", "box", "تطوير منتجات الذكاء الاصطناعي", "جميع المستويات", "المديرون وطلاب إدارة الأعمال والمؤسسون وفرق المنتجات وغير المهندسين",
     "حوّل أفكار الذكاء الاصطناعي إلى منتجات يستخدمها الناس: اختيار المشكلة، وبناء نموذج أولي، وقياس القيمة.", "موجز للمنتج ونموذج أولي قابل للتجربة."),
]
ROLES = {"trainer": "مدرب شركات", "resource": "محاضر لبرامج تطوير أعضاء هيئة التدريس وورش العمل", "mentor": "مرشد مختبرات ومشاريع",
         "consultant": "مستشار ذكاء اصطناعي", "fde": "مهندس نشر ميداني"}
FEES = [("نصف يوم (3 ساعات)", "$500 – $1,000"), ("يوم واحد", "$1,200 – $2,500"), ("يومان", "$2,200 – $4,500"),
        ("3 أيام", "$3,200 – $6,500"), ("5 أيام", "$5,000 – $10,000"), ("معسكر تدريبي (عدة أسابيع)", None)]
FORM_ERR = "عذرًا، تعذّر إرسال النموذج. يرجى مراسلتنا بالبريد الإلكتروني أو عبر واتساب."
FORM_PREVIEW = "هذه نسخة للمعاينة، لذلك لم يُرسل شيء. في الموقع المباشر يصل النموذج إلى فريق GenAI Smart Solutions."


def pages(c):
    """c is build.py's namespace: shared icons, contact details, head() and escaping."""
    icon, I, CFG, LOGO = c["icon"], c["I"], c["CFG"], c["LOGO"]
    phone = f'<a dir="ltr" class="num" href="tel:{CFG["phone"].replace("-", "")}">{CFG["phone_display"]}</a>'
    mail = lambda k: f'<a dir="ltr" class="num" href="mailto:{CFG[k]}">{CFG[k]}</a>'
    uae = "مكتب 503، مبنى فيصل-1،<br>شارع الملك فيصل، الشارقة،<br>الإمارات العربية المتحدة"
    partner = c["PARTNER_UAE_AR"]
    wa_hello = "مرحبًا GenAI Smart Solutions، لدي استفسار."

    def cards(items, cls="four"):
        return f'<div class="grid {cls}">' + "".join(f'<div class="card">{icon(I[i])}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + "</div>"

    def header(path, en):
        cur = ' aria-current="page"'
        links = "".join(f'<a href="{h}"{cur if h == path else ""}>{t}</a>' for h, t in NAV)
        return f'''<header class="top"><div class="wrap">
<a class="logo" href="ar.html">{LOGO}<span>{c["BRAND"]}<small>استشارات وتدريب في الذكاء الاصطناعي</small></span></a>
<a class="lang" href="{en}" lang="en" hreflang="en" dir="ltr">English</a>
<button class="menu" aria-expanded="false" aria-controls="nav">القائمة</button>
<nav id="nav" class="nav" aria-label="القائمة الرئيسية">{links}</nav>
</div></header>
<main id="main">
'''

    footer = f'''</main>
<footer class="band foot-site"><div class="wrap">
<div class="cols">
<div><a class="logo" href="ar.html">{LOGO}<span>{c["BRAND"]}<small>استشارات وتدريب في الذكاء الاصطناعي</small></span></a>
<p style="margin-top:14px">استشارات وتدريب عملي في الذكاء الاصطناعي للكليات والشركات والمهنيين في الهند والإمارات وخارجهما.</p>
<p>{phone}<br>{mail("email")}</p></div>
<div><h2>الصفحات</h2><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
<div><h2>صفحات بالإنجليزية</h2><ul><li><a href="join.html">الوظائف المفتوحة</a></li><li><a href="about.html">من نحن</a></li><li><a href="agent-starter-kit.html">دليل مجاني لبناء الوكلاء</a></li></ul></div>
<div><h2>السياسات (بالإنجليزية)</h2><ul><li><a href="privacy.html">الخصوصية</a></li><li><a href="terms.html">الشروط والأحكام</a></li><li><a href="refunds.html">الإلغاء والاسترداد</a></li><li><a href="delivery.html">التسليم</a></li></ul></div>
</div>
<div class="base"><span>&copy; <span id="year">2026</span> {c["BRAND"]}، وحدة تابعة لشركة {c["PARENT"]}.</span></div>
</div></footer>
<a class="wa-float" href="ar-contact.html#whatsapp" data-wa="{wa_hello}" aria-label="راسلنا عبر واتساب">{c["WA_ICON"]}</a>
<script src="js/main.js" defer></script>
</body>
</html>
'''

    def title(eyebrow, h1, lede, extra=""):
        return f'''<section class="band ptitle"><div class="wrap">
<p class="crumbs"><a href="ar.html">الرئيسية</a> / {eyebrow}</p>
<h1>{h1}</h1>
<p class="lede">{lede}</p>{extra}
</div></section>
'''

    def cta(h, p, topic, label="أرسل استفسارك"):
        return f'''<section class="band deep"><div class="wrap row" style="justify-content:space-between">
<div><h2 style="margin:0">{h}</h2><p class="lede" style="margin:8px 0 0">{p}</p></div>
<div class="row"><a class="btn" href="ar-contact.html?topic={topic}">{label}</a><a class="btn alt" href="ar-contact.html#whatsapp" data-wa="{wa_hello}">راسلنا عبر واتساب</a></div>
</div></section>
'''

    opt = '<span class="opt">(اختياري)</span>'
    form_attrs = f'method="POST" data-netlify="true" netlify-honeypot="company" data-form data-err="{FORM_ERR}" data-preview="{FORM_PREVIEW}"'
    hidden = lambda n: f'''<input type="hidden" name="form-name" value="{n}"><input type="hidden" name="language" value="Arabic">
<p class="hp"><label>اتركه فارغًا <input name="company" tabindex="-1" autocomplete="off"></label></p>'''
    privacy = f'<a href="privacy.html">سياسة الخصوصية</a>{EN}'
    uae_block = f'<p>{partner}<br>{uae}</p><p class="note">هذا موقع شريكنا. للاستفسارات من الإمارات، يرجى الاتصال بنا أو مراسلتنا عبر واتساب على {phone}.</p>'

    P = {}
    P["ar.html"] = ("استشارات وتدريب في الذكاء الاصطناعي", "استشارات وتدريب عملي في الذكاء الاصطناعي للشركات والكليات والمهنيين في الإمارات والهند وخارجهما.", f'''<section class="band hero-band"><div class="wrap">
<p class="eyebrow">استشارات وتدريب في الذكاء الاصطناعي</p>
<h1>استشارات وتدريب في الذكاء الاصطناعي، من أول أمر إلى الأنظمة متعددة الوكلاء</h1>
<p class="lede">نساعدك على تخطيط حلول الذكاء الاصطناعي وبنائها وتشغيلها، ونقدم تدريبًا عمليًا للطلاب وأعضاء هيئة التدريس والمهنيين والشركات، في الإمارات والهند وخارجهما.</p>
<div class="row"><a class="btn" href="ar-contact.html?topic=consulting">اطلب استشارة</a><a class="btn alt" href="ar-contact.html?topic=workshop">احجز ورشة عمل</a></div>
</div></section>

<section class="band tint"><div class="wrap">
<h2>استشارات الذكاء الاصطناعي</h2>
<p class="lede">من الفكرة الأولى إلى نظام يعمل: نقدم المشورة، ونبني مع فريقك، وندعمك بعد الإطلاق.</p>
{cards(SERVICES[:4])}
<p style="margin-top:24px"><a class="btn alt" href="ar-consulting.html">جميع خدمات الاستشارات</a></p>
</div></section>

<section class="band"><div class="wrap">
<h2>ستة برامج تدريبية</h2>
<p class="lede">كل برنامج عملي، ومبني على مهام حقيقية، ونعدّله ليناسب المجموعة.</p>
<div class="grid three">{"".join(f'<a class="card" href="ar-programmes.html#{k}" style="text-decoration:none;color:inherit">{icon(I[i])}<h3>{t}</h3><p class="k">{lv}</p><p>{b}</p></a>' for k, i, t, lv, _, b, _o in PROGRAMMES)}</div>
</div></section>

<section class="band tint"><div class="wrap">
<h2>نعمل مع الإمارات</h2>
<div class="grid two">
<div class="card region"><h3>شريكنا في الإمارات</h3>{uae_block}</div>
<div class="card region"><h3>للشركات والمؤسسات</h3><p>تدريب للشركات وورش عمل وبرامج للمؤسسات في دبي والشارقة وفي جميع أنحاء الإمارات، في مقركم أو عبر الإنترنت.</p><a class="more" href="ar-workshops.html">ورش العمل وتدريب الشركات</a></div>
</div>
</div></section>

<section class="band"><div class="wrap">
<h2>انضم إلينا</h2>
<p class="lede">ندعو المدربين والمستشارين والمهندسين ومعاهد التدريب وشركات الاستشارات إلى العمل معنا.</p>
<div class="grid three">{"".join(f'<a class="card" href="{c["job_page"](r)}" style="text-decoration:none;color:inherit"><h3>{ROLES[r["id"]]}</h3><span class="more" style="color:var(--brand)">التفاصيل والتقديم{EN}</span></a>' for r in c["ROLES"])}
<a class="card" href="ar-partner.html" style="text-decoration:none;color:inherit"><h3>معاهد التدريب وشركات الاستشارات</h3><span class="more" style="color:var(--brand)">كن شريكًا لنا</span></a></div>
</div></section>
''' + cta("هل تريد تدريبًا على الذكاء الاصطناعي في مؤسستك؟", "أخبرنا عن المشاركين والمواعيد، وسنعدّ لك جلسة مناسبة.", "corporate"))

    ways = [("جلسات استشارية", "جلسات قصيرة مع خبير لمراجعة فكرة أو خطة أو اختيار مورّد."), ("تنفيذ المشاريع", "مشروع محدد، مثل نموذج أولي أو روبوت محادثة أو سير عمل بالوكلاء، ننفذه مع فريقك."),
            ("دعم مستمر", "دعم شهري لتحسين أنظمة الذكاء الاصطناعي ومراقبتها وتوسيعها بعد الإطلاق."), ("مهندسون في مقرك", "مهندسون يعملون في مكتبك في الإمارات أو الهند أو خارجهما.")]
    P["ar-consulting.html"] = ("استشارات الذكاء الاصطناعي", "استشارات في الذكاء الاصطناعي للشركات والكليات والشركات الناشئة: الاستراتيجية والنماذج الأولية والأتمتة والمواقع والتسويق.",
        title("الاستشارات", "استشارات الذكاء الاصطناعي", "مساعدة عملية لاختيار حلول الذكاء الاصطناعي وبنائها وتشغيلها، إضافة إلى المواقع والتسويق ووسائل التواصل الاجتماعي والمحتوى التدريبي.") + f'''
<section class="band"><div class="wrap"><h2>ماذا نقدم لك</h2>{cards(SERVICES)}</div></section>
<section class="band tint"><div class="wrap"><h2>دعم الشركات الناشئة والمواقع والتسويق</h2>{cards(DIGITAL, "three")}</div></section>
<section class="band deep"><div class="wrap"><h2>طرق الدعم</h2>
<div class="grid four">{"".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in ways)}</div>
<p style="margin-top:16px">تعتمد الرسوم على نطاق العمل. نؤكد لك الرسوم كاملة في عرض سعر مكتوب قبل الدفع.</p></div></section>
<section class="band"><div class="wrap"><h2>خطوات العمل</h2><ol class="steps">
<li><b>مكالمة تعارف</b>نتعرف على أهدافك وبياناتك وأنظمتك.</li><li><b>التقييم</b>نقترح أفضل حالات الاستخدام مع الجهد والقيمة والمخاطر.</li><li><b>النموذج الأولي</b>نبني نسخة صغيرة تعمل ونجربها مع مستخدمين حقيقيين.</li><li><b>التشغيل</b>نربطها بأنظمتك ونجهز المراقبة.</li><li><b>التدريب والتسليم</b>يتعلم فريقك تشغيلها وتحسينها.</li></ol></div></section>
''' + cta("لديك فكرة أو مشكلة؟", "احجز مكالمة لنناقشها معًا.", "consulting", "احجز مكالمة"))

    P["ar-programmes.html"] = ("برامج التدريب على الذكاء الاصطناعي", "برامج تدريب عملية في هندسة الأوامر والوكلاء الأذكياء وهندسة الذكاء الاصطناعي وتطوير المنتجات.",
        title("التدريب", "برامج التدريب على الذكاء الاصطناعي", "برامج عملية لدارسي الهندسة والإدارة وغيرهم، من الطلاب إلى كبار المهنيين.") + f'''
<section class="band"><div class="wrap"><div class="grid two">{"".join(f"""<article class="card prog" id="{k}">{icon(I[i])}<h3>{t}</h3><div class="meta"><span class="tag">{lv}</span></div><p>{b}</p><p class="k"><b>لمن:</b> {w}</p><p><b>ستخرج بـ:</b> {o}</p>
<div class="foot"><a href="programmes.html#{k}">المحتوى التفصيلي{EN}</a><a class="btn alt" href="ar-contact.html?topic=training&amp;programme={k}">استفسر</a></div></article>""" for k, i, t, lv, w, b, o in PROGRAMMES)}</div>
<p class="note" style="margin-top:20px">تعتمد الرسوم على عدد الأيام وطريقة التقديم وحجم المجموعة: <a href="ar-workshops.html#fees">اطلع على رسوم ورش العمل</a>.</p></div></section>
''' + cta("لا تعرف من أين تبدأ؟", "أخبرنا عن مجموعتك وأهدافك، وسنقترح برنامجًا مناسبًا.", "training"))

    corp = [("users", "جميع الموظفين", "الذكاء الاصطناعي التوليدي وهندسة الأوامر للعمل اليومي، مع قواعد استخدام آمن تناسب سياسة شركتك."),
            ("code", "الفرق الهندسية", "الوكلاء الأذكياء والأنظمة متعددة الوكلاء وهندسة الذكاء الاصطناعي، باستخدام تقنياتكم."),
            ("chart", "المديرون والقادة", "استراتيجية الذكاء الاصطناعي واختيار حالات الاستخدام والحوكمة، في جلسات تنفيذية قصيرة.")]
    hosp = [("bell", "مكتب الاستقبال", "الرد على رسائل الضيوف بالبريد الإلكتروني وواتساب، بعدة لغات."), ("calendar", "الحجوزات والمبيعات", "كتابة عروض الأسعار وعروض المجموعات ورسائل المتابعة."),
            ("food", "الأغذية والمشروبات", "كتابة أوصاف القوائم وخطط الفعاليات ونصوص البيع الإضافي."), ("bed", "التدبير الفندقي", "إعداد قوائم المهام وملاحظات المناوبات وأدلة التدريب."),
            ("megaphone", "التسويق", "إعداد المنشورات والعروض والرد على التقييمات."), ("chart", "المديرون", "تلخيص آراء الضيوف والتقارير، والتخطيط لوكلاء الذكاء الاصطناعي.")]
    P["ar-workshops.html"] = ("ورش العمل وتدريب الشركات", "ورش عمل وتدريب للشركات والكليات والفنادق على الذكاء الاصطناعي في دبي والشارقة وجميع أنحاء الإمارات.",
        title("ورش العمل", "ورش العمل وتدريب الشركات", "نخطط وننفذ جلسات عملية في الذكاء الاصطناعي في مقركم أو جامعتكم، أو ندعم فعالياتكم بالمدربين والمرشدين.") + f'''
<section class="band" id="corporate"><div class="wrap"><h2>تدريب الشركات</h2><p class="lede">تدريب داخلي للفرق التي تستخدم الذكاء الاصطناعي أو تبنيه أو تديره، في مكتبكم أو عبر الإنترنت.</p>{cards(corp, "")}</div></section>
<section class="band tint" id="colleges"><div class="wrap grid two" style="align-items:start">
<div class="card"><h2>للكليات والجامعات</h2><ul class="tick"><li>ورش عمل عملية ليوم أو يومين</li><li>برامج قصيرة ومعسكرات تدريبية لطلاب السنة النهائية</li><li>إرشاد مشاريع التخرج</li><li>تصميم الهاكاثونات وتحكيمها</li></ul></div>
<div class="card"><h2>لأعضاء هيئة التدريس</h2><ul class="tick"><li>الذكاء الاصطناعي التوليدي للمعلمين</li><li>الوكلاء الأذكياء مع تمارين مختبرية</li><li>الذكاء الاصطناعي في كتابة الأبحاث، مع النزاهة الأكاديمية</li></ul><p class="note">المدة المعتادة: 5 أيام، عبر الإنترنت أو في الحرم الجامعي، مع شهادات للمشاركين.</p></div>
</div></section>
<section class="band deep" id="hospitality"><div class="wrap"><h2>الذكاء الاصطناعي للضيافة</h2><p class="lede">تدريب عملي للفنادق والمنتجعات والمطاعم وشركات السفر. لا حاجة إلى البرمجة.</p>
{cards(hosp, "")}
<p style="margin-top:20px"><b>بيانات الضيوف أولًا.</b> يتعلم الموظفون ألا يدخلوا بيانات جوازات السفر أو البطاقات أو أرقام الهواتف في أدوات الذكاء الاصطناعي، وأن يراجعوا كل رد قبل إرساله.</p>
<div class="row"><a class="btn" href="ar-contact.html?topic=hospitality">احجز ورشة تجريبية</a><a class="btn alt" href="downloads/ai-for-hospitality-brochure.pdf" download>حمّل الكتيب (PDF بالإنجليزية)</a></div></div></section>
<section class="band" id="fees"><div class="wrap"><h2>رسوم ورش العمل</h2><p class="lede">هذه الرسوم للإمارات والدول الأخرى خارج الهند، وهي للمجموعة كاملة (حتى 25 شخصًا) وليست للفرد، ويمكن مناقشتها.</p>
<div class="tablewrap" style="max-width:640px"><table style="min-width:0"><caption class="sr">رسوم ورش العمل حسب المدة</caption><thead><tr><th scope="col">المدة</th><th scope="col">الرسوم بالدولار الأمريكي</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{a}</th><td>' + (f'<span dir="ltr">{b}</span>' if b else "حسب عرض السعر") + "</td></tr>" for a, b in FEES)}</tbody></table></div>
<p class="note" style="margin-top:16px">السفر والإقامة للجلسات في مقركم على حساب الجهة المستضيفة. نؤكد الرسوم النهائية في عرض سعر مكتوب قبل الدفع.</p></div></section>
<section class="band tint"><div class="wrap"><h2>شريكنا في الإمارات</h2><div class="card region" style="max-width:640px">{uae_block}</div></div></section>
''' + cta("خطط لورشة عمل معنا", "أخبرنا بالموضوع والمواعيد وعدد المشاركين.", "workshop"))

    work = [("brief", "Corporate training", "تدريب الشركات", "تدريب لفرق الشركات على الذكاء الاصطناعي التوليدي والوكلاء الأذكياء وهندسة الذكاء الاصطناعي."),
            ("cap", "Workshops and FDPs", "ورش العمل وبرامج أعضاء هيئة التدريس", "جلسات للطلاب وأعضاء هيئة التدريس في الكليات والجامعات."),
            ("target", "AI consultancy projects", "مشاريع استشارات الذكاء الاصطناعي", "تخطيط حلول الذكاء الاصطناعي للعملاء وبناؤها وتشغيلها."),
            ("users", "Trainer and manpower support", "توفير المدربين والكوادر", "مدربون ومرشدو مختبرات ومهندسون للمهام والفعاليات.")]
    P["ar-partner.html"] = ("كن شريكًا لنا", "ندعو معاهد التدريب وشركات الاستشارات في الإمارات والهند وخارجهما إلى العمل معنا.",
        title("كن شريكًا لنا", "معاهد التدريب وشركات الاستشارات: اعملوا معنا", "ندعو معاهد التدريب وشركات الاستشارات إلى الانضمام إلينا في مهام مختلفة، في الإمارات والهند ودول أخرى.", '<div class="row"><a class="btn" href="#partner">أرسل بياناتك</a></div>') + f'''
<section class="band"><div class="wrap"><h2>مهام يمكننا تنفيذها معًا</h2>{cards([(i, t, d) for i, _, t, d in work])}</div></section>
<section class="band tint"><div class="wrap"><h2>كيف نعمل</h2><ol class="steps"><li><b>أرسل بياناتك</b>أخبرنا عن مؤسستك في النموذج أدناه.</li><li><b>محادثة</b>نتواصل معك لمناقشة مجالات العمل المشترك.</li><li><b>المهام</b>نتفق كتابيًا على عمل كل جهة والمدفوعات والشروط قبل بدء أي مهمة.</li></ol></div></section>
<section class="band" id="partner"><div class="wrap" style="max-width:900px">
<form name="partner-application" {form_attrs} data-ok="شكرًا لك. وصلتنا بياناتك وسنتواصل معك بشأن العمل المشترك.">
{hidden("partner-application")}
<h2 style="margin:0">أخبرنا عن مؤسستك</h2>
<div class="f2"><label for="p-org">اسم المؤسسة<input id="p-org" name="organisation" required autocomplete="organization"></label>
<label for="p-type">نوع المؤسسة<select id="p-type" name="type" required><option value="">اختر</option><option value="Training institute">معهد تدريب</option><option value="Consultancy">شركة استشارات</option><option value="Other">أخرى</option></select></label></div>
<div class="f2"><label for="p-name">اسم مسؤول التواصل<input id="p-name" name="name" required autocomplete="name"></label>
<label for="p-title">المنصب<input id="p-title" name="position" required autocomplete="organization-title"></label></div>
<div class="f2"><label for="p-email">البريد الإلكتروني<input id="p-email" name="email" type="email" dir="ltr" required autocomplete="email"></label>
<label for="p-phone">الهاتف أو واتساب<input id="p-phone" name="phone" type="tel" dir="ltr" required autocomplete="tel"></label></div>
<div class="f2"><label for="p-loc">المدينة والدولة<input id="p-loc" name="location" required placeholder="مثال: الشارقة، الإمارات"></label>
<label for="p-web"><span>الموقع أو صفحة لينكدإن {opt}</span><input id="p-web" name="website" type="url" dir="ltr" placeholder="https://"></label></div>
<fieldset><legend>المهام التي تهمك</legend><div class="f2">{"".join(f'<label class="check"><input type="checkbox" name="assignments" value="{v}"> {t}</label>' for _, v, t, _d in work)}</div></fieldset>
<label for="p-about">عن مؤسستك<textarea id="p-about" name="about" required placeholder="ما تقدمونه، والتدريبات أو المشاريع التي نفذتموها، وكيف تودون العمل معنا."></textarea></label>
<label class="check"><input type="checkbox" name="consent" required> <span>أوافق على أن تحفظ GenAI Smart Solutions هذه البيانات وتتواصل معي بشأن العمل المشترك، كما هو موضح في {privacy}.</span></label>
<button class="btn" type="submit">إرسال</button>
<p class="msg" role="status" tabindex="-1"></p>
</form></div></section>
''')

    topics = [("consulting", "استشارات الذكاء الاصطناعي"), ("training", "برنامج تدريبي"), ("workshop", "ورشة عمل للطلاب"), ("fdp", "برنامج لأعضاء هيئة التدريس"),
              ("corporate", "تدريب الشركات"), ("hospitality", "الذكاء الاصطناعي للضيافة"), ("manpower", "مدربون أو مرشدون لفعاليتنا"), ("other", "موضوع آخر")]
    aud = [("Engineering students", "طلاب الهندسة"), ("Management or MBA students", "طلاب الإدارة"), ("Non-engineering students", "طلاب تخصصات أخرى"), ("Faculty", "أعضاء هيئة التدريس"),
           ("Working professionals", "مهنيون عاملون"), ("Corporate team", "فريق شركة"), ("Leaders and managers", "قادة ومديرون")]
    modes = [("On campus or on site", "في مقركم أو الحرم الجامعي"), ("Online", "عبر الإنترنت"), ("Hybrid", "مدمج")]
    opts = lambda xs: "".join(f'<option value="{v}">{t}</option>' for v, t in xs)
    P["ar-contact.html"] = ("اتصل بنا", "تواصل مع GenAI Smart Solutions بشأن التدريب وورش العمل والاستشارات في الذكاء الاصطناعي.",
        title("اتصل بنا", "اتصل بنا", "أخبرنا بما تحتاج إليه وسنعود إليك بخطة.") + f'''
<section class="band"><div class="wrap grid two" style="align-items:start">
<form name="enquiry" {form_attrs} data-ok="شكرًا لك. وصلنا استفسارك وسنرد عليك قريبًا.">
{hidden("enquiry")}
<h2 style="margin:0">أرسل استفسارك</h2>
<div class="f2"><label for="e-name">الاسم<input id="e-name" name="name" required autocomplete="name"></label>
<label for="e-org"><span>المؤسسة {opt}</span><input id="e-org" name="organisation" autocomplete="organization"></label></div>
<div class="f2"><label for="e-email">البريد الإلكتروني<input id="e-email" name="email" type="email" dir="ltr" required autocomplete="email"></label>
<label for="e-phone"><span>الهاتف أو واتساب {opt}</span><input id="e-phone" name="phone" type="tel" dir="ltr" autocomplete="tel"></label></div>
<div class="f2"><label for="e-topic">موضوع الاهتمام<select id="e-topic" name="topic" required><option value="">اختر</option>{opts(topics)}</select></label>
<label for="e-prog"><span>البرنامج {opt}</span><select id="e-prog" name="programme"><option value="">لم أحدد بعد</option>{opts([(p[0], p[2]) for p in PROGRAMMES])}</select></label></div>
<div class="f2"><label for="e-aud"><span>المشاركون {opt}</span><select id="e-aud" name="audience"><option value="">اختر</option>{opts(aud)}</select></label>
<label for="e-size"><span>عدد المشاركين {opt}</span><input id="e-size" name="participants" type="number" min="1" inputmode="numeric"></label></div>
<div class="f2"><label for="e-country">الدولة والمدينة<input id="e-country" name="location" required placeholder="مثال: الإمارات، دبي"></label>
<label for="e-mode"><span>طريقة التقديم {opt}</span><select id="e-mode" name="mode"><option value="">اختر</option>{opts(modes)}</select></label></div>
<label for="e-dates"><span>المواعيد المفضلة {opt}</span><input id="e-dates" name="dates"></label>
<label for="e-msg">الرسالة<textarea id="e-msg" name="message" required></textarea></label>
<label class="check"><input type="checkbox" name="consent" required> <span>أوافق على أن تتواصل معي GenAI Smart Solutions بشأن هذا الاستفسار، كما هو موضح في {privacy}.</span></label>
<button class="btn" type="submit">إرسال الاستفسار</button>
<p class="msg" role="status" tabindex="-1"></p>
</form>
<div class="ways">
<div id="whatsapp"><h3>واتساب</h3><p>أسرع طريقة للتواصل معنا.</p><a class="btn wa" href="https://wa.me/{CFG["whatsapp"]}" data-wa="{wa_hello}">تحدث معنا عبر واتساب</a></div>
<div><h3>الهاتف</h3><p>{phone}</p></div>
<div><h3>البريد الإلكتروني</h3><p>الاستفسارات العامة: {mail("email")}<br>التدريب وورش العمل: {mail("email_training")}</p></div>
<div><h3>شريكنا في الإمارات</h3>{uae_block}</div>
<div><h3>مكتب الهند</h3><p dir="ltr" class="addr">{c["BRAND"]}<br>{c["ADDRESS"]}</p></div>
</div>
</div></section>
''')

    en_of = {a: e for e, a in PAIRS.items()}
    return {path: c["head"](t, d, path, lang="ar") + header(path, en_of[path]) + body + footer for path, (t, d, body) in P.items()}
