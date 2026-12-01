"""Bilingual case studies and employment history."""

CASES = {
    "golden-cloud": {
        "tags": ("Oracle APEX", "PL/SQL", "Oracle Database", "ORDS", "APEX Office Print"),
        "copy": (
            ("Enterprise project", "Golden Cloud",
             "I designed the Oracle schema and built the core PL/SQL packages, APEX modules and reports for a bilingual recruitment SaaS platform.",
             (
                 ("Operational scope", "The platform brought customer records, contracts, worker availability, and recruitment requests into one workflow. Its modules also covered worker rental, service transfers, partner agencies, HR, and accounting."),
                 ("My contribution", "I analyzed requirements with the team, designed the Oracle database schema, and developed the core PL/SQL packages, APEX modules, and reports."),
                 ("Reporting and integration", "I worked on operational reports, document generation with APEX Office Print, and REST APIs with ORDS. The demo shows filtering by country, status, and date."),
             )),
            ("مشروع مؤسسي", "Golden Cloud",
             "صمّمت قاعدة بيانات منصة استقدام ثنائية اللغة وطوّرت حزم PL/SQL الأساسية ووحدات APEX والتقارير ضمن فريق الشبكة الذهبية.",
             (
                 ("نطاق المنصة", "جمعت المنصة سجلات العملاء والعقود وتوفّر العمالة وطلبات الاستقدام في مسار عمل واحد. وشملت وحداتها تأجير العمالة ونقل الخدمات والمكاتب الشريكة والموارد البشرية والحسابات."),
                 ("دوري في المشروع", "حلّلت المتطلبات مع الفريق، وصمّمت قاعدة بيانات Oracle، وطوّرت حزم PL/SQL الأساسية ووحدات Oracle APEX والتقارير."),
                 ("التقارير والتكامل", "عملت على تقارير التشغيل وتوليد المستندات باستخدام APEX Office Print وواجهات REST باستخدام ORDS. يوضّح الفيديو فلترة التقارير حسب الدولة والحالة والتاريخ."),
             )),
        ),
    },
    "financial-ledger": {
        "repo": "financial-ledger-api",
        "tags": ("Python", "FastAPI", "REST", "Double-entry accounting"),
        "copy": (
            ("Public demo", "Financial Ledger API",
             "A double-entry accounting demo with vouchers, a chart of accounts, and trial balance reporting.",
             (
                 ("Accounting workflow", "The API models a chart of accounts, voucher workflows, and double-entry journals. The trial balance illustrates how debit and credit entries feed reporting."),
                 ("Oracle experience", "The accompanying case study describes the Oracle experience behind the demo and provides context for the public implementation."),
             )),
            ("نموذج برمجي عام", "Financial Ledger API",
             "نموذج محاسبة بالقيد المزدوج يضم السندات ودليل الحسابات وميزان المراجعة.",
             (
                 ("سير العمل المحاسبي", "تمثّل الواجهة البرمجية دليل الحسابات ومسار السندات والقيود المحاسبية المزدوجة. ويبيّن ميزان المراجعة كيف تنتقل القيود المدينة والدائنة إلى التقارير."),
                 ("الخبرة على Oracle", "تشرح دراسة الحالة المرفقة الخبرة على Oracle التي استند إليها النموذج المنشور."),
             )),
        ),
    },
    "loan-management": {
        "repo": "loan-management-system",
        "tags": ("Python", "FastAPI", "REST", "Microfinance"),
        "copy": (
            ("Public demo", "Financing Management Demo with FastAPI",
             "A Python demo using synthetic data to illustrate financing calculations and repayment schedules.",
             (
                 ("Loan workflow", "The demo illustrates credit workflows and how loan terms drive amortization and repayment schedules."),
                 ("Oracle experience", "The accompanying case study describes the Oracle microfinance experience that informed the public implementation."),
             )),
            ("نموذج برمجي عام", "نموذج إدارة التمويلات باستخدام FastAPI",
             "نموذج بايثون يستخدم بيانات توضيحية لاحتساب أقساط التمويل وإعداد جداول السداد.",
             (
                 ("جدولة التمويل", "يوضّح النموذج مسار العمل الائتماني وكيف تُستخدم شروط التمويل في احتساب الأقساط وإعداد جداول السداد."),
                 ("الخبرة على Oracle", "تشرح دراسة الحالة المرفقة خبرة تطوير أنظمة التمويل الأصغر على Oracle التي استند إليها النموذج المنشور."),
             )),
        ),
    },
}

ROLES = (
    (
        ("Golden Network for Information Systems Technology · Jeddah",
         "Software Engineer (Oracle APEX &amp; PL/SQL)", "Aug 2022 – Aug 2026",
         "Analyzed requirements, designed Oracle database schemas, and built PL/SQL packages, Oracle APEX modules, reports, and REST integrations for the Golden Cloud recruitment platform."),
        ("National Microfinance Foundation · Sanaa",
         "Senior Oracle APEX &amp; PL/SQL Developer", "Apr 2020 – Aug 2022",
         "Developed financing assessments, repayment workflows, Nano payment reconciliation, and an APEX application for journal review, posting, and financial closing. Led end-to-end development of financial reports in JasperReports."),
        ("Abu Nabil Alqaramani for Trading &amp; Investment Co. · Sanaa",
         "Oracle APEX &amp; PL/SQL Developer", "Jan 2018 – Mar 2020",
         "Developed Hayat for money transfers and financial account opening and management. Built the APIs connecting the mobile app to Hayat and developed its JasperReports reports end to end."),
        ("ADWAR Youth Development", "Database Management Assistant", "2017",
         "Supported database management and reporting."),
        ("ADWAR Youth Development", "Data Entry Officer", "2016",
         "Maintained program records and supported data quality."),
    ),
    (
        ("الشبكة الذهبية لتقنية نظم المعلومات · جدة",
         "مهندس برمجيات Oracle APEX وPL/SQL", "أغسطس 2022 – أغسطس 2026",
         "حلّلت المتطلبات وصمّمت قاعدة بيانات Oracle وطوّرت حزم PL/SQL ووحدات Oracle APEX والتقارير وتكاملات REST لمنصة Golden Cloud للاستقدام."),
        ("المؤسسة الوطنية للتمويل الأصغر · صنعاء",
         "مطوّر أول Oracle APEX وPL/SQL", "أبريل 2020 – أغسطس 2022",
         "طوّرت نظام التمويلات ودراسة الجدوى ومتابعة الأقساط، ومطابقة مدفوعات Nano، وتطبيق القيود والترحيلات والإقفالات المحاسبية. وتولّيت تطوير التقارير المالية كاملة باستخدام JasperReports."),
        ("شركة أبو نبيل القرماني للتجارة والاستثمار · صنعاء",
         "مطوّر Oracle APEX وPL/SQL", "يناير 2018 – مارس 2020",
         "طوّرت نظام حياة للحوالات وفتح الحسابات المالية وإدارتها، وبنيت واجهات API لربط تطبيق الجوال بالنظام، وتولّيت تطوير التقارير كاملة باستخدام JasperReports."),
        ("أدوار لتنمية الشباب", "مساعد إدارة قواعد البيانات", "2017",
         "ساندت إدارة قواعد البيانات وإعداد التقارير."),
        ("أدوار لتنمية الشباب", "مسؤول إدخال البيانات", "2016",
         "حدّثت سجلات البرامج وساعدت في ضبط جودة البيانات."),
    ),
)


# Public descriptions only; private source repositories are not linked or exported.
_NEW_CASES = {
    "hayat": {
        "category": "enterprise",
        "period": ("Oracle APEX & PL/SQL Developer · Jan 2018 – Mar 2020", "مطوّر Oracle APEX وPL/SQL · يناير 2018 – مارس 2020"),
        "tags": ("Oracle APEX", "PL/SQL", "Mobile APIs"),
        "flow": (("Mobile app", "Hayat APIs", "Financial accounts and transfers"), ("تطبيق الجوال", "واجهات حياة البرمجية", "الحسابات المالية والحوالات")),
        "copy": (
            ("Abu Nabil Alqaramani", "Hayat · Money transfers and financial accounts",
             "At Abu Nabil Alqaramani in Sanaa, I developed Hayat for opening and managing financial accounts and handling money transfers.", (
                ("Accounts and transfers", "I developed the account-opening and management workflows alongside money transfer operations in Hayat."),
                ("Mobile integration", "I built the APIs that connect the mobile application to Hayat's backend."),
            )),
            ("شركة أبو نبيل القرماني للتجارة والاستثمار", "حياة للحوالات والحسابات المالية",
             "طوّرت لدى القرماني في صنعاء نظام حياة لفتح الحسابات المالية وإدارتها وتنفيذ الحوالات.", (
                ("الحسابات والحوالات", "طوّرت مسارات فتح الحسابات المالية وإدارتها وعمليات الحوالات داخل النظام."),
                ("تكامل تطبيق الجوال", "بنيت الواجهات البرمجية التي تربط تطبيق الجوال بنظام حياة."),
            )),
        ),
    },
    "national-microfinance": {
        "category": "enterprise",
        "tags": ("Oracle APEX", "PL/SQL", "ORDS", "JasperReports"),
        "period": ("Senior Oracle APEX & PL/SQL Developer · Apr 2020 – Aug 2022", "مطوّر أول لتطبيقات Oracle APEX وPL/SQL · أبريل 2020 – أغسطس 2022"),
        "flow": (("Financing request", "Feasibility assessment", "Approval", "Repayment tracking"), ("طلب التمويل", "دراسة الجدوى", "الموافقة", "متابعة السداد")),
        "copy": (
            ("National Microfinance Foundation", "Microfinance systems",
             "In Sanaa, I developed Oracle applications for assessing financing requests, reconciling Nano payments, and posting and closing accounting entries.", (
                 ("Financing Management System", "I developed screens for financial and agricultural feasibility assessments and financing approvals. PL/SQL calculations broke each repayment into principal, profit, and fees and tracked the remaining balance, with financial reports in JasperReports."),
                 ("Nano payments", "I developed ORDS APIs for bill payments, mobile top-ups, and financing services. The reconciliation workflow matches a payment to its accounting entry and flags transactions missing a voucher for review."),
                 ("Reconciliation example", "If an illustrative Nano payment of 1,000 has no matching voucher, the missing match becomes an item for review. This shows how the payment record and the accounting entry are checked together."),
                 ("Journal posting and closing", "I developed the APEX application for entering, reviewing, and posting journals, recording receipt and payment vouchers, and closing profit and loss accounts and handling currency closing entries. It also includes the chart of accounts and cost centers."),
             )),
            ("المؤسسة الوطنية للتمويل الأصغر", "أنظمة التمويل الأصغر",
             "في صنعاء، طوّرت تطبيقات Oracle لدراسة طلبات التمويل، ومطابقة مدفوعات Nano، وترحيل القيود المحاسبية وإقفالها.", (
                 ("نظام التمويلات", "طوّرت شاشات دراسة الجدوى المالية والزراعية والموافقة على التمويل. واستخدمت PL/SQL لتوزيع الدفعة على أصل التمويل والأرباح والرسوم ومتابعة الرصيد المتبقي، وأعددت التقارير المالية باستخدام JasperReports."),
                 ("مدفوعات Nano", "طوّرت واجهات ORDS لسداد الفواتير وشحن الرصيد وخدمات التمويل. وفي مسار المطابقة، يربط النظام عملية الدفع بالقيد المحاسبي ويحدّد المعاملات التي تفتقد سندًا لمراجعتها."),
                 ("مثال على المطابقة", "إذا وردت دفعة Nano افتراضية بمبلغ ١٠٠٠ ولم يُعثر على سند يقابلها، تظهر الدفعة للمراجعة. يوضّح المثال كيف يرتبط سجل الدفع بالقيد المحاسبي عند المطابقة."),
                 ("تطبيق القيود والترحيلات والإقفالات", "طوّرت تطبيق APEX لإدخال القيود ومراجعتها وترحيلها، وإصدار سندات القبض والصرف، وتنفيذ إقفالات الأرباح والخسائر والعملات. ويشمل التطبيق أيضًا الدليل المحاسبي ومراكز التكلفة."),
             )),
        ),
    },
    "apex-ai-lab": {
        "category": "personal",
        "tags": ("Oracle APEX", "APEXlang", "SQLcl", "Shell"),
        "period": ("Technical lab · Oracle developer tooling", "مختبر تقني · أدوات تطوير Oracle"),
        "flow": (("Export", "Edit APEXlang", "Validate", "Import"), ("تصدير التطبيق", "تحرير APEXlang", "التحقق", "الاستيراد")),
        "copy": (
            ("Technical lab", "APEX AI Lab", "I use an item-management app to explore how to export an Oracle APEX application, make an AI-assisted change in APEXlang, review the change, and validate it before import.", (
                ("What I built", "The lab includes a report, a form, and a search page in APEXlang. SQLcl scripts export and import the application, with a validation step before import."),
                ("Example change", "The item form accepts an amount above zero and up to 5,000. Checking zero, 5,000, and a value above 5,000 makes the intended boundary explicit during review."),
                ("Repeatability", "Shell tests cover environment loading, application selection, and the export, validation, and import runners."),
            )),
            ("مختبر تقني", "APEX AI Lab", "أستخدم تطبيقًا تجريبيًا لإدارة الأصناف لاختبار دورة تطوير Oracle APEX، بدءًا من التصدير وتعديل ملفات APEXlang بمساعدة الذكاء الاصطناعي، ثم مراجعة التغيير والتحقق منه قبل الاستيراد.", (
                ("التطبيق التجريبي", "يضم التطبيق تقريرًا ونموذج إدخال وصفحة بحث مكتوبة بصيغة APEXlang. تستخدم أدوات التصدير والاستيراد SQLcl، وتتحقق خطوة مستقلة من ملفات التطبيق قبل استيرادها."),
                ("مثال على تغيير", "يقبل نموذج الصنف مبلغًا أكبر من صفر وحتى ٥٠٠٠. يمكن مراجعة القاعدة بمقارنة سلوك النموذج عند الصفر، وعند ٥٠٠٠، وعند قيمة تتجاوز الحد."),
                ("اختبار أدوات التطوير", "تغطي اختبارات Shell تحميل إعدادات البيئة واختيار التطبيق وتشغيل أدوات التصدير والتحقق والاستيراد."),
            )),
        ),
    },
    "ordermind": {
        "category": "personal",
        "tags": ("Laravel", "PHP", "AI integrations", "JSON Schema", "Evaluation"),
        "flow": (("Order text / image", "Model integration", "Schema + domain validation", "Structured order"), ("نص أو صورة طلب", "تكامل النموذج", "تحقق من المخطط وقواعد المجال", "طلب منظم")),
        "copy": (
            ("Personal project · In development", "OrderMind", "Turning order text and images into structured, validated data with AI model integrations.", (
                ("Idea and ownership", "I conceived and developed OrderMind from scratch as a personal project, using AI-assisted development tools."),
                ("Implementation", "The Laravel/PHP application combines model integrations with schema validation, domain checks, provider routing, retry handling, and cost controls."),
                ("Quality and scope", "An evaluation framework supports extraction-quality assessment. This case study describes development work; no public launch or measured accuracy is claimed."),
            )),
            ("مشروع شخصي · قيد التطوير", "OrderMind", "تحويل نصوص الطلبات وصورها إلى بيانات منظمة قابلة للتحقق باستخدام تكاملات نماذج الذكاء الاصطناعي.", (
                ("الفكرة والملكية", "ابتكرت فكرة OrderMind وطوّرت المشروع من الصفر كمشروع شخصي بمساعدة أدوات الذكاء الاصطناعي."),
                ("التنفيذ", "يجمع تطبيق Laravel وPHP تكاملات النماذج والتحقق من مخطط البيانات وقواعد المجال، مع توجيه المزوّدين وإدارة إعادة المحاولة والتكلفة."),
                ("الجودة ونطاق العرض", "يتضمن المشروع إطارًا لتقييم جودة الاستخراج. تصف هذه الدراسة العمل التطويري، ولا تعلن إطلاقًا عامًا أو أرقام دقة غير مقاسة."),
            )),
        ),
    },
    "z-studio": {
        "category": "personal",
        "tags": ("Python", "FastAPI", "Celery", "Provider adapters", "Background tasks"),
        "flow": (("Content request", "Dependent tasks", "Provider adapters", "Stored outputs + execution status"), ("طلب محتوى", "مهام مترابطة", "موائمات المزوّدين", "مخرجات محفوظة وحالة التنفيذ")),
        "copy": (
            ("Personal project · In development", "Z-STUDIO OS", "A Python backend for coordinating content generation and media processing through provider integrations and background tasks.", (
                ("Idea and ownership", "I conceived and developed Z-STUDIO OS from scratch as a personal project, using AI-assisted development tools."),
                ("Backend engineering", "Python, FastAPI, and Celery support provider adapters, dependency-aware background tasks, execution-state tracking, and output storage."),
                ("Integration scope", "The implementation connects text and media capabilities within traceable workflows. This overview does not claim a public launch or verification of every live provider pipeline."),
            )),
            ("مشروع شخصي · قيد التطوير", "Z-STUDIO OS", "نظام خلفي ببايثون لتنسيق توليد المحتوى ومعالجة الوسائط عبر تكاملات المزوّدين والمهام الخلفية.", (
                ("الفكرة والملكية", "ابتكرت فكرة Z-STUDIO OS وطوّرت المشروع من الصفر كمشروع شخصي بمساعدة أدوات الذكاء الاصطناعي."),
                ("هندسة النظام الخلفي", "يستخدم المشروع Python وFastAPI وCelery لربط موائمات المزوّدين بمهام خلفية مترابطة، مع تتبع حالة التنفيذ وتخزين المخرجات."),
                ("نطاق التكامل", "ينظم قدرات النص والوسائط ضمن مسارات قابلة للتتبع. لا تعني هذه النبذة إطلاقًا عامًا أو التحقق من جميع مسارات المزوّدين الحية."),
            )),
        ),
    },
    "shabic": {
        "category": "enterprise",
        "tags": ("Laravel", "PHP", "Order management", "Payment tracking"),
        "flow": (("Browse catalog", "Reserve inventory", "Track payment attempts", "Update seller balance"), ("تصفّح الكتالوج", "حجز من المخزون", "متابعة محاولات الدفع", "تحديث رصيد البائع")),
        "copy": (
            ("Company project", "Shabic", "A company application that connects time-limited inventory reservations and payment tracking with commissions and seller balances.", (
                ("My contribution", "I developed Shabic end to end for a company, using AI-assisted development tools throughout the work."),
                ("Order reservations", "When two customers request the same card, the reservation service locks the inventory record while it assigns the card. Expired reservations release the card back to inventory."),
                ("Payment tracking", "The backend records individual payment attempts and tracks their status for each order."),
                ("Seller accounting", "The ledger records sale credits and distinguishes the seller’s balance from the amount available to withdraw. A pending withdrawal sets aside that amount until it is settled or refunded."),
            )),
            ("مشروع شركة", "Shabic", "تطبيق لشركة يربط حجز المخزون لمدة محددة ومتابعة الدفع بحساب العمولات وأرصدة البائعين.", (
                ("دوري في المشروع", "تولّيت تطوير Shabic كاملًا لصالح شركة، مستخدمًا أدوات الذكاء الاصطناعي لمساعدتي في أعمال التطوير."),
                ("حجز الطلبات", "عندما يطلب عميلان البطاقة نفسها، تقفل خدمة الحجز سجل المخزون أثناء تخصيصها. وعند انتهاء الحجز، تعود البطاقة إلى المخزون."),
                ("متابعة الدفع", "يسجّل النظام محاولات الدفع كلًا على حدة ويتابع حالة كل محاولة على الطلب."),
                ("حسابات البائع", "يسجّل دفتر الأستاذ مستحقات البيع ويميّز بين رصيد البائع والمبلغ المتاح للسحب. عند طلب السحب يُحجز المبلغ حتى تُسوّى العملية أو يُعاد إلى الرصيد المتاح."),
            )),
        ),
    },
}
CASES.update(_NEW_CASES)
CASE_ORDER = ("golden-cloud", "national-microfinance", "hayat", "shabic", "apex-ai-lab", "financial-ledger", "loan-management", "ordermind", "z-studio")
CASES = {slug: CASES[slug] for slug in CASE_ORDER}
