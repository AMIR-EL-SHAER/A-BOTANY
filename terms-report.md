# تقرير الصوت والمصطلحات — A-ZOOLOGY (النسخة الكاملة)

- التاريخ: 2026-11-27
- المصدر: `E:\zoology-book` (النسخة الكاملة — وليس `demo.html`).
- لم يُعدّل أي ملف موجود؛ أُنشئ فقط هذا الملف `terms-report.md`.

## ١) آلية القراءة الصوتية — ماذا يستخدم الكود؟

**الخلاصة:** وقت التشغيل يعتمد على **ملفات MP3 جاهزة** (`audio/`) كمسار أساسي. **Web Speech API** (`speechSynthesis` / `SpeechSynthesisUtterance`) يظهر **كخطة بديلة فقط** عند فشل ملف MP3 الخاص بقراءة الوحدة، ولا يُستخدم لنطق المصطلحات. **لا يوجد طلب TTS خارجي أثناء التشغيل** (لا `fetch` ولا `XMLHttpRequest` للصوت). خدمة TTS خارجية (Microsoft Edge / `edge-tts`) تُستخدم **فقط في أداة التوليد غير المضمّنة** `tools/gen_audio.py` لإنشاء ملفات MP3 مسبقًا.

| الملف | السطر | الدالة / الكود | الوظيفة |
|---|---:|---|---|
| `app.js` | 1183 | `const audio = new Audio()` | مشغّل ملفات MP3 لقراءة الوحدة |
| `app.js` | 1187–1195 | `blockText(b)` | يحوّل كل block إلى النص الذي يُقرأ: `p/note/h → x`، `def → "${ar}. ${x}"`، `ul → items.join(". ")`، `table → ""`، `img → cap` |
| `app.js` | 1197–1204 | `startUnitAudio(u)` | يجهّز قائمة blocks القابلة للقراءة ويبدأ التشغيل |
| `app.js` | 1206–1218 | `playCurrent()` | يضبط `audio.src = "audio/${unit.id}-${item.i}.mp3"` (ملف MP3 جاهز) |
| `app.js` | 1220–1233 | `speakFallback(item)` | **Web Speech API**: `new SpeechSynthesisUtterance(blockText(item.b))` مع `lang = "ar-EG"` واختيار أول صوت يبدأ بـ `ar` |
| `app.js` | 1235–1247 | `nextAudio()` / `stopAudio()` | تتابع/إيقاف، مع `speechSynthesis.cancel()` |
| `app.js` | 1256–1257 | `audioURL(p)` | `new URL(p, document.baseURI).href` — يحلّ مسار MP3 نسبةً لرابط الصفحة |
| `app.js` | 1258–1268 | `unlockAudio()` | فتح الصوت بإشارة WAV صامتة بعد أول `pointerdown`/`touchstart` |
| `app.js` | 1269–1275 | `audioFail(src, err)` | تنبيه عند غياب ملف MP3 |
| `app.js` | 1276–1329 | `speakTerm(t)` | نطق المصطلح: `term-en-${key}.mp3` ← `term-${key}.mp3` ← `term-def-${key}.mp3` بفواصل ٤٠٠ms؛ لا يستخدم Web Speech API إطلاقًا |
| `app.js` | 1331–1333 | `slug(s)` | يحوّل المسافات إلى `_` ويشطب `\ / : * ? " < > |` لتكوين اسم الملف |
| `tools/gen_audio.py` | 1–121 | `edge_tts.Communicate(text, voice)` | أداة توليد MP3: `en-US-AriaNeural` للإنجليزي، `ar-EG-SalmaNeural` للعربي والشرح — تتطلب `pip install edge-tts` وإنترنت وقت التوليد فقط |
| `index.html` | — | `<script src="content.js">`, `app.js` | النسخة الكاملة لا تحمّل `demo.html`؛ `codes.js` للدخول فقط وليس له علاقة بالصوت |
| `service-worker.js` | — | تخزين MP3 / JS / CSS | لا يولّد صوتًا، يخزّن الملفات فقط |
| `demo.html` | 123–275 | `speakTerm` / `speakFallback` | نسخة تجريبية مستقلة — خارج نطاق هذا التقرير (مذكورة للمقارنة فقط) |

**مسارات ملفات الصوت المستخدمة فعليًا:**

- قراءة الوحدة: `audio/<unit-id>-<block-index>.mp3` — مثال `audio/u01-0.mp3`.
- نطق المصطلح: `audio/term-en-<slug>.mp3`، `audio/term-<slug>.mp3`، `audio/term-def-<slug>.mp3` — مثال `term-en-علم_الحياة.mp3`.
- لغة الصوت: الملفات الإنجليزية بصوت `en-US-AriaNeural`، والعربية بصوت `ar-EG-SalmaNeural` (من `gen_audio.py`). في الـ fallback فقط يُضبط `lang = "ar-EG"` صراحةً في الكود.

## ٢) جدول المصطلحات (مرتّبة أبجديًا، بدون تكرار)

العمود «التكرار» = عدد مرات ظهور نص المصطلح العربي حرفيًا في `content.js` (بما فيه تعريفه في القاموس وذكره داخل الشرح/الأسئلة). العمود «النص المرسل للصوت» يُظهر النص الفعلي الذي يُنطق عند الضغط على 🔊؛ `—` تعني أنه مطابق تمامًا لما كُتب في `en`/`ar`/`def` (لا استبدال). الحالات التي يختلف فيها النص مذكورة في القسم ٤. اختصارات lang: `en-US` = `en-US-AriaNeural`، `ar-EG` = `ar-EG-SalmaNeural` (وفي الـ fallback: `ttsUtter.lang = "ar-EG"`).

| المصطلح كما كُتب (عربي / إنجليزي-لاتيني) | الملف | السطر | النص المرسل للصوت (إن اختلف) | lang | التكرار |
|---|---|---:|---|---|---:|
| الانفحة / Abomasum | content.js | 1299 | — | en-US / ar-EG | 2 |
| الامتصاص / Absorption | content.js | 224 | — | en-US / ar-EG | 10 |
| الأكاروسات / Acari | content.js | 1849 | — | en-US / ar-EG | 15 |
| التراكم / Accumulation | content.js | 229 | — | en-US / ar-EG | 4 |
| عديمة التجويف / Acoelomata | content.js | 796 | — | en-US / ar-EG | 7 |
| النقل النشط / Active transport | content.js | 404 | — | en-US / ar-EG | 6 |
| Aphasmidia / Adenophorea | content.js | 1206 | — | en-US / ar-EG | 2 |
| نسيج دهني / Adipose tissue | content.js | 2536 | — | en-US / ar-EG | 1 |
| البيات الصيفي / Aestivation | content.js | 2261 | — | en-US / ar-EG | 3 |
| علم الحيوان الزراعي / Agricultural Zoology | content.js | 106 | — | en-US / ar-EG | 2 |
| الأكياس الهوائية / Air sacs | content.js | 2146 | — | en-US / ar-EG | 5 |
| الأحماض الأمينية / Amino acids | content.js | 564 | — | en-US / ar-EG | 6 |
| البرمائيات / Amphibia | content.js | 2084 | — | en-US / ar-EG | 17 |
| السهيم / Amphioxus | content.js | 669 | — | en-US / ar-EG | 8 |
| مزدوجة القطبية / Amphipathic | content.js | 358 | — | en-US / ar-EG | 2 |
| التناظر / Analogy | content.js | 793 | — | en-US / ar-EG | 11 |
| علم سلوك الحيوان / Animal Behavior | content.js | 158 | — | en-US / ar-EG | 3 |
| المجتمع الحيواني / Animal community | content.js | 2319 | — | en-US / ar-EG | 1 |
| علم بيئة الحيوان / Animal Ecology | content.js | 159 | — | en-US / ar-EG | 2 |
| علم التوزيع الجغرافي / Animal Zoogeography | content.js | 160 | — | en-US / ar-EG | 2 |
| التزاوج غير المتكافئ / Anisogamy | content.js | 930 | — | en-US / ar-EG | 1 |
| الحلقيات / Annelida | content.js | 1464 | — | en-US / ar-EG | 49 |
| التضاد / Antagonism | content.js | 2326 | — | en-US / ar-EG | 3 |
| القوس الأورطي / Aortic arch | content.js | 2149 | — | en-US / ar-EG | 5 |
| القمة / Apex | content.js | 1925 | — | en-US / ar-EG | 3 |
| الزائدة الدودية / Appendix | content.js | 3098 | — | en-US / ar-EG | 5 |
| الخلايا المتجولة / Archaeocytes | content.js | 984 | — | en-US / ar-EG | 2 |
| المعي البدائي / Archenteron | content.js | 677 | — | en-US / ar-EG | 7 |
| نسيج فجوي / Areolar tissue | content.js | 2534 | — | en-US / ar-EG | 1 |
| القراد اللين / Argasidae | content.js | 1855 | — | en-US / ar-EG | 5 |
| المفصليات / Arthropoda | content.js | 1591 | — | en-US / ar-EG | 42 |
| التصنيف الصناعي / Artificial classification | content.js | 737 | — | en-US / ar-EG | 6 |
| العظيمات السمعية / Auditory ossicles | content.js | 2189 | — | en-US / ar-EG | 1 |
| البيئة الذاتية / Autoecology | content.js | 2256 | — | en-US / ar-EG | 3 |
| ذاتية التعدد العوائل / Autoheteroxenous | content.js | 2827 | — | en-US / ar-EG | 2 |
| الطيور / Aves | content.js | 2143 | — | en-US / ar-EG | 75 |
| القصبة الهيكلية / Axostyle | content.js | 850 | — | en-US / ar-EG | 2 |
| جهاز بيرمان / Baermann funnel | content.js | 1409 | — | en-US / ar-EG | 2 |
| غشاء قاعدي / Basement membrane | content.js | 2469 | — | en-US / ar-EG | 4 |
| التماثل الجانبي / Bilateral symmetry | content.js | 791 | — | en-US / ar-EG | 6 |
| الانشطار الثنائي / Binary fission | content.js | 923 | — | en-US / ar-EG | 4 |
| التسمية الثنائية / Binomial nomenclature | content.js | 732 | — | en-US / ar-EG | 4 |
| علم الحياة / Biology | content.js | 105 | — | en-US / ar-EG | 5 |
| الزائدة ثنائية التفرع / Biramous appendage | content.js | 1599 | — | en-US / ar-EG | 1 |
| طرف ثنائي التفرع / Biramous appendage | content.js | 2977 | — | en-US / ar-EG | 2 |
| ذوات المصراعين / Bivalvia | content.js | 1928 | — | en-US / ar-EG | 13 |
| الجوف المعدي / Blastocoel | content.js | 674 | — | en-US / ar-EG | 4 |
| الفلجات / Blastomeres | content.js | 671 | — | en-US / ar-EG | 1 |
| الفتحة الأريمية / Blastopore | content.js | 678 | — | en-US / ar-EG | 5 |
| البلاستولة / Blastula | content.js | 673 | — | en-US / ar-EG | 10 |
| الصفائح الدموية / Blood platelets | content.js | 2608 | — | en-US / ar-EG | 2 |
| رئة كتابية / Book lung | content.js | 2904 | — | en-US / ar-EG | 3 |
| الكتب الرئوية / Book lungs | content.js | 1790 | — | en-US / ar-EG | 9 |
| التبرعم / Budding | content.js | 927 | — | en-US / ar-EG | 8 |
| الأعور / Caecum | content.js | 3097 | — | en-US / ar-EG | 9 |
| الدرقة / Carapace | content.js | 1662 | — | en-US / ar-EG | 7 |
| الكربوهيدرات / Carbohydrates | content.js | 562 | — | en-US / ar-EG | 11 |
| الخلية / Cell | content.js | 273 | — | en-US / ar-EG | 123 |
| دورة حياة الخلية / Cell cycle | content.js | 617 | — | en-US / ar-EG | 5 |
| النظرية الخلوية / Cell Theory | content.js | 276 | — | en-US / ar-EG | 7 |
| السنتروسوم / Centrosome | content.js | 480 | — | en-US / ar-EG | 2 |
| الرأسقدميات / Cephalopoda | content.js | 1929 | — | en-US / ar-EG | 18 |
| السركاريا / Cercaria | content.js | 1145 | — | en-US / ar-EG | 12 |
| الزوائد الملقطية / Chelicerae | content.js | 1600 | — | en-US / ar-EG | 12 |
| كلابيات / Chelicerae | content.js | 2905 | — | en-US / ar-EG | 5 |
| حاملات الزوائد الملقطية / Chelicerata | content.js | 1787 | — | en-US / ar-EG | 4 |
| مفردات الأرجل / Chilopoda | content.js | 1666 | — | en-US / ar-EG | 3 |
| الخلايا المطوقة / Choanocytes | content.js | 983 | — | en-US / ar-EG | 10 |
| الأسماك الغضروفية / Chondrichthyes | content.js | 2036 | — | en-US / ar-EG | 12 |
| الكروماتين / Chromatin | content.js | 529 | — | en-US / ar-EG | 4 |
| الأهداب / Cilia | content.js | 855 | — | en-US / ar-EG | 21 |
| الهدبيات / Ciliophora | content.js | 978 | — | en-US / ar-EG | 7 |
| الذؤبات / Cirri | content.js | 856 | — | en-US / ar-EG | 4 |
| الانشطار / Cleavage | content.js | 670 | — | en-US / ar-EG | 12 |
| السرج / Clitellum | content.js | 1466 | — | en-US / ar-EG | 6 |
| الفتحة المجمعية / Cloaca | content.js | 2091 | — | en-US / ar-EG | 1 |
| دوران مغلق / Closed circulation | content.js | 2864 | — | en-US / ar-EG | 3 |
| الخلايا اللاسعة / Cnidocytes | content.js | 1043 | — | en-US / ar-EG | 2 |
| الشرنقة / Cocoon | content.js | 1539 | — | en-US / ar-EG | 5 |
| الجوفمعويات / Coelenterata | content.js | 1040 | — | en-US / ar-EG | 19 |
| المعايشة / Commensalism | content.js | 2263 | — | en-US / ar-EG | 6 |
| الأعين المركبة / Compound eyes | content.js | 1738 | — | en-US / ar-EG | 1 |
| الصدفين / Conchiolin | content.js | 1919 | — | en-US / ar-EG | 2 |
| المكثف / Condenser | content.js | 2422 | — | en-US / ar-EG | 5 |
| الاقتران / Conjugation | content.js | 931 | — | en-US / ar-EG | 14 |
| الفجوة المنقبضة / Contractile vacuole | content.js | 479 | — | en-US / ar-EG | 5 |
| المفرق الشرياني / Conus arteriosus | content.js | 2087 | — | en-US / ar-EG | 2 |
| سلفات النحاس / Copper sulfate | content.js | 1971 | — | en-US / ar-EG | 3 |
| الجسم الرباعي / Corpora quadrigemina | content.js | 2194 | — | en-US / ar-EG | 2 |
| غطاء الشريحة / Coverslip | content.js | 2376 | — | en-US / ar-EG | 1 |
| الغدد الحرقفية / Coxal glands | content.js | 1665 | — | en-US / ar-EG | 6 |
| الأعراف / Cristae | content.js | 478 | — | en-US / ar-EG | 2 |
| العبور الوراثي / Crossing over | content.js | 621 | — | en-US / ar-EG | 5 |
| القشريات / Crustacea | content.js | 1661 | — | en-US / ar-EG | 28 |
| الجليد / Cuticle | content.js | 1592 | — | en-US / ar-EG | 11 |
| القشرة الكيتينية / Cuticle | content.js | 2791 | — | en-US / ar-EG | 1 |
| الكيوتيكل / Cuticle | content.js | 1199 | — | en-US / ar-EG | 7 |
| الحويصلة المثانية / Cysticercus | content.js | 1151 | — | en-US / ar-EG | 1 |
| الانقسام السيتوبلازمي / Cytokinesis | content.js | 623 | — | en-US / ar-EG | 2 |
| علم الخلية / Cytology | content.js | 149 | — | en-US / ar-EG | 2 |
| السيتوبلازم / Cytoplasm | content.js | 313 | — | en-US / ar-EG | 36 |
| الهيكل الخلوي / Cytoskeleton | content.js | 481 | — | en-US / ar-EG | 3 |
| DNA / Deoxyribonucleic acid | content.js | 531 | — | en-US / ar-EG | 26 |
| الحجاب الحاجز / Diaphragm | content.js | 2188 | — | en-US / ar-EG | 5 |
| الانتشار / Diffusion | content.js | 400 | — | en-US / ar-EG | 17 |
| الهضم / Digestion | content.js | 223 | — | en-US / ar-EG | 75 |
| مزدوجات الأرجل / Diplopoda | content.js | 1667 | — | en-US / ar-EG | 5 |
| الحبل العصبي الأنبوبي / Dorsal tubular nerve cord | content.js | 2033 | — | en-US / ar-EG | 1 |
| التعفير / Dusting | content.js | 1969 | — | en-US / ar-EG | 4 |
| علم البيئة / Ecology | content.js | 2255 | — | en-US / ar-EG | 10 |
| النظام البيئي / Ecosystem | content.js | 107 | — | en-US / ar-EG | 3 |
| طفيل خارجي / Ectoparasite | content.js | 2942 | — | en-US / ar-EG | 1 |
| متطفل خارجي / Ectoparasite | content.js | 1403 | — | en-US / ar-EG | 1 |
| الإكتوبلازم / Ectoplasm | content.js | 2645 | — | en-US / ar-EG | 3 |
| التبرز / Egestion | content.js | 226 | — | en-US / ar-EG | 5 |
| الغضروف المرن / Elastic cartilage | content.js | 2573 | — | en-US / ar-EG | 4 |
| المجهر الإلكتروني / Electron microscope | content.js | 278 | — | en-US / ar-EG | 3 |
| علم الأجنة / Embryology | content.js | 151 | — | en-US / ar-EG | 2 |
| يرقة متكيسة / Encysted larva | content.js | 2828 | — | en-US / ar-EG | 1 |
| التحوصل / Encystment | content.js | 924 | — | en-US / ar-EG | 8 |
| متطفل داخلي / Endoparasite | content.js | 1404 | — | en-US / ar-EG | 1 |
| الشبكة الإندوبلازمية / Endoplasmic reticulum | content.js | 473 | — | en-US / ar-EG | 11 |
| الانبعاجي / Enterocoel | content.js | 800 | — | en-US / ar-EG | 2 |
| الطبقة السطحية / Epicuticle | content.js | 1593 | — | en-US / ar-EG | 8 |
| لسان المزمار / Epiglottis | content.js | 2190 | — | en-US / ar-EG | 4 |
| التجويف الحقيقي / Eucoelom | content.js | 1461 | — | en-US / ar-EG | 10 |
| تجويف حقيقي / Eucoelomata | content.js | 798 | — | en-US / ar-EG | 6 |
| حقيقية النواة / Eukaryotic | content.js | 311 | — | en-US / ar-EG | 7 |
| الإخراج / Excretion | content.js | 230 | — | en-US / ar-EG | 47 |
| الشق الإخراجي / Excretory pore | content.js | 2794 | — | en-US / ar-EG | 2 |
| الإكسوسيتوزس / Exocytosis | content.js | 408 | — | en-US / ar-EG | 5 |
| هيكل خارجي / Exoskeleton | content.js | 2903 | — | en-US / ar-EG | 9 |
| البقعة العينية / Eyespot | content.js | 2681 | — | en-US / ar-EG | 4 |
| النقل المسهل / Facilitated transport | content.js | 403 | — | en-US / ar-EG | 4 |
| العائلة / Family | content.js | 734 | — | en-US / ar-EG | 6 |
| الريش / Feathers | content.js | 2144 | — | en-US / ar-EG | 23 |
| خلية ليفية / Fibroblast | content.js | 2535 | — | en-US / ar-EG | 2 |
| العائل النهائي / Final host | content.js | 1148 | — | en-US / ar-EG | 10 |
| الضابط الدقيق / Fine adjustor | content.js | 2423 | — | en-US / ar-EG | 5 |
| الأسواط / Flagella | content.js | 854 | — | en-US / ar-EG | 14 |
| السوط / Flagellum | content.js | 2680 | — | en-US / ar-EG | 21 |
| الخلايا اللهبية / Flame cells | content.js | 1047 | — | en-US / ar-EG | 5 |
| النموذج الفسيفسائي السائل / Fluid mosaic model | content.js | 359 | — | en-US / ar-EG | 4 |
| السلسلة الغذائية / Food chain | content.js | 109 | — | en-US / ar-EG | 9 |
| السلاسل الغذائية / Food chains | content.js | 2317 | — | en-US / ar-EG | 4 |
| الفجوة الغذائية / Food vacuole | content.js | 859 | — | en-US / ar-EG | 2 |
| الشبكة الغذائية / Food web | content.js | 2318 | — | en-US / ar-EG | 5 |
| المثقبات / Foraminifera | content.js | 933 | — | en-US / ar-EG | 6 |
| الشكل والحجم / Form and Size | content.js | 220 | — | en-US / ar-EG | 4 |
| دودة الفم المفتوح / Gapeworm | content.js | 1297 | — | en-US / ar-EG | 5 |
| البطنقدميات / Gastropoda | content.js | 1927 | — | en-US / ar-EG | 11 |
| الجاسترولا / Gastrula | content.js | 676 | — | en-US / ar-EG | 3 |
| التبطين / Gastrulation | content.js | 675 | — | en-US / ar-EG | 3 |
| علم الوراثة / Genetics | content.js | 157 | — | en-US / ar-EG | 2 |
| الجنس / Genus | content.js | 733 | — | en-US / ar-EG | 31 |
| الخلية العملاقة / Giant cell | content.js | 1405 | — | en-US / ar-EG | 2 |
| حوصلة / Gizzard | content.js | 2865 | — | en-US / ar-EG | 22 |
| الرأس الكاذب / Gnathosoma | content.js | 1850 | — | en-US / ar-EG | 4 |
| جهاز جولجي / Golgi apparatus | content.js | 475 | — | en-US / ar-EG | 8 |
| القطعة الحاملة / Gravid proglottid | content.js | 1153 | — | en-US / ar-EG | 1 |
| القطعة المحملة / Gravid proglottid | content.js | 2757 | — | en-US / ar-EG | 3 |
| المادة السنجابية / Grey matter | content.js | 2611 | — | en-US / ar-EG | 2 |
| النمو / Growth | content.js | 216 | — | en-US / ar-EG | 39 |
| الجوانين / Guanine | content.js | 2042 | — | en-US / ar-EG | 4 |
| الجوانو / Guano | content.js | 2148 | — | en-US / ar-EG | 3 |
| الجسم المرشد / Gubernaculum | content.js | 1203 | — | en-US / ar-EG | 1 |
| الموطن / Habitat | content.js | 2258 | — | en-US / ar-EG | 14 |
| التجويف الدموي / Haemocoel | content.js | 1596 | — | en-US / ar-EG | 4 |
| الهيموسيانين / Haemocyanin | content.js | 1597 | — | en-US / ar-EG | 2 |
| هيمونكوس / Haemonchus contortus | content.js | 1298 | — | en-US / ar-EG | 1 |
| عضو هالر / Haller's organ | content.js | 1858 | — | en-US / ar-EG | 3 |
| دبابيس الاتزان / Halteres | content.js | 1736 | — | en-US / ar-EG | 1 |
| قناة هافرس / Haversian canal | content.js | 2570 | — | en-US / ar-EG | 6 |
| التطور الناقص / Hemimetabola | content.js | 1731 | — | en-US / ar-EG | 2 |
| خنثوي / Hermaphrodite | content.js | 2720 | — | en-US / ar-EG | 2 |
| الزعنفة غير المتجانسة / Heterocercal fin | content.js | 2039 | — | en-US / ar-EG | 1 |
| البيات الشتوي / Hibernation | content.js | 1967 | — | en-US / ar-EG | 6 |
| النظام الهرمي / Hierarchical system | content.js | 736 | — | en-US / ar-EG | 4 |
| الهيرودين / Hirudin | content.js | 1542 | — | en-US / ar-EG | 3 |
| العلقيات / Hirudinea | content.js | 1469 | — | en-US / ar-EG | 6 |
| علم الأنسجة / Histology | content.js | 150 | — | en-US / ar-EG | 3 |
| التطور الكامل / Holometabola | content.js | 1732 | — | en-US / ar-EG | 3 |
| التغذية النباتية / Holophytic nutrition | content.js | 860 | — | en-US / ar-EG | 1 |
| التغذية الحيوانية / Holozoic nutrition | content.js | 861 | — | en-US / ar-EG | 1 |
| الزعنفة المتجانسة / Homocercal fin | content.js | 2038 | — | en-US / ar-EG | 1 |
| التطابق / Homology | content.js | 792 | — | en-US / ar-EG | 6 |
| العائل / Host | content.js | 2322 | — | en-US / ar-EG | 83 |
| الهيالوبلازم / Hyaloplasm | content.js | 472 | — | en-US / ar-EG | 3 |
| البشرة / Hypodermis | content.js | 1200 | — | en-US / ar-EG | 19 |
| تحت الفم / Hypostome | content.js | 1857 | — | en-US / ar-EG | 2 |
| hypostome / Hypostome | content.js | 2941 | — | en-US / ar-EG | 1 |
| الجسم الحقيقي / Idiosoma | content.js | 1851 | — | en-US / ar-EG | 2 |
| اللفائفي / Ileum | content.js | 3096 | — | en-US / ar-EG | 6 |
| الطور المعدي / Infective stage | content.js | 1300 | — | en-US / ar-EG | 20 |
| الاغتذاء / Ingestion | content.js | 222 | — | en-US / ar-EG | 2 |
| السيفون الشهيقي / Inhalant siphon | content.js | 3018 | — | en-US / ar-EG | 1 |
| المواد غير العضوية / Inorganic matter | content.js | 565 | — | en-US / ar-EG | 2 |
| الحشرات / Insecta | content.js | 1730 | — | en-US / ar-EG | 45 |
| القرص البيني / Intercalated disc | content.js | 2500 | — | en-US / ar-EG | 3 |
| العائل المتوسط / Intermediate host | content.js | 1147 | — | en-US / ar-EG | 10 |
| الطور البيني / Interphase | content.js | 618 | — | en-US / ar-EG | 6 |
| الحاجز بين البطينين / Interventricular septum | content.js | 2090 | — | en-US / ar-EG | 1 |
| التخلل / Intussusception | content.js | 228 | — | en-US / ar-EG | 4 |
| الانفعالية / Irritability | content.js | 231 | — | en-US / ar-EG | 2 |
| التزاوج المتكافئ / Isogamy | content.js | 929 | — | en-US / ar-EG | 1 |
| القراد الجامد / Ixodidae | content.js | 1854 | — | en-US / ar-EG | 16 |
| محفظة / Lacuna | content.js | 2572 | — | en-US / ar-EG | 6 |
| الخط الجانبي / Lateral line | content.js | 3055 | — | en-US / ar-EG | 5 |
| العلق / Leech | content.js | 1543 | — | en-US / ar-EG | 19 |
| الحياة / Life | content.js | 213 | — | en-US / ar-EG | 37 |
| الرباط / Ligament | content.js | 1923 | — | en-US / ar-EG | 2 |
| المجهر الضوئي / Light microscope | content.js | 277 | — | en-US / ar-EG | 2 |
| الليبيدات / Lipids | content.js | 563 | — | en-US / ar-EG | 3 |
| الحركة / Locomotion | content.js | 214 | — | en-US / ar-EG | 36 |
| الليسوسومات / Lysosomes | content.js | 476 | — | en-US / ar-EG | 5 |
| النواة الخضرية / Macronucleus | content.js | 851 | — | en-US / ar-EG | 1 |
| النواة الكبيرة / Macronucleus | content.js | 2683 | — | en-US / ar-EG | 7 |
| أنابيب ملبيجي / Malpighian tubules | content.js | 1598 | — | en-US / ar-EG | 13 |
| الثدييات / Mammalia | content.js | 2187 | — | en-US / ar-EG | 53 |
| مظاهر الحياة / Manifestations of life | content.js | 212 | — | en-US / ar-EG | 8 |
| البرنس / Mantle | content.js | 1916 | — | en-US / ar-EG | 26 |
| الجيوب الحاضنة / Marsupium | content.js | 1669 | — | en-US / ar-EG | 1 |
| السوطيات / Mastigophora | content.js | 977 | — | en-US / ar-EG | 11 |
| الميدوزا / Medusa | content.js | 1041 | — | en-US / ar-EG | 5 |
| الميوزي / Meiosis | content.js | 620 | — | en-US / ar-EG | 10 |
| الميزنشيم / Mesenchyme | content.js | 986 | — | en-US / ar-EG | 2 |
| مزنشيمة / Mesenchyme | content.js | 2533 | — | en-US / ar-EG | 3 |
| البطن الأمامي / Mesosoma | content.js | 1792 | — | en-US / ar-EG | 5 |
| التمثيل الغذائي / Metabolism | content.js | 225 | — | en-US / ar-EG | 2 |
| الميتاسركاريا / Metacercaria | content.js | 1146 | — | en-US / ar-EG | 13 |
| تبادل الأجيال / Metagenesis | content.js | 1044 | — | en-US / ar-EG | 3 |
| البطن الخلفي / Metasoma | content.js | 1793 | — | en-US / ar-EG | 1 |
| الثدييات الكيسية / Metatheria | content.js | 2193 | — | en-US / ar-EG | 3 |
| الميتازوا / Metazoa | content.js | 795 | — | en-US / ar-EG | 1 |
| النواة التناسلية / Micronucleus | content.js | 852 | — | en-US / ar-EG | 1 |
| شريحة مجهرية / Microscope slide | content.js | 2375 | — | en-US / ar-EG | 1 |
| ميكروتوم / Microtome | content.js | 2425 | — | en-US / ar-EG | 6 |
| الخملات / Microvilli | content.js | 357 | — | en-US / ar-EG | 1 |
| خملات / Microvilli | content.js | 2473 | — | en-US / ar-EG | 4 |
| الميراسيديم / Miracidium | content.js | 1142 | — | en-US / ar-EG | 6 |
| الأكاروس / Mite | content.js | 2975 | — | en-US / ar-EG | 23 |
| الميتوكوندريا / Mitochondria | content.js | 477 | — | en-US / ar-EG | 11 |
| الميتوزي / Mitosis | content.js | 619 | — | en-US / ar-EG | 10 |
| الرخويات / Mollusca | content.js | 1915 | — | en-US / ar-EG | 46 |
| الانسلاخ / Molting | content.js | 1204 | — | en-US / ar-EG | 12 |
| علم الشكل والتركيب / Morphology | content.js | 155 | — | en-US / ar-EG | 2 |
| الدور التوتي / Morula | content.js | 672 | — | en-US / ar-EG | 2 |
| RNA الرسول / mRNA | content.js | 532 | — | en-US / ar-EG | 2 |
| الإفرازات المخاطية / Mucus | content.js | 1970 | — | en-US / ar-EG | 1 |
| الحويصلة العضلية / Muscle cyst | content.js | 1296 | — | en-US / ar-EG | 1 |
| لييفات عضلية / Myofibrils | content.js | 2499 | — | en-US / ar-EG | 2 |
| الخيوط العضلية / Myonemes | content.js | 857 | — | en-US / ar-EG | 3 |
| الطبقة اللؤلؤية / Nacreous layer | content.js | 1922 | — | en-US / ar-EG | 3 |
| التوازن الطبيعي / Natural balance | content.js | 108 | — | en-US / ar-EG | 3 |
| التصنيف الطبيعي / Natural classification | content.js | 738 | — | en-US / ar-EG | 4 |
| يرقة Nauplius / Nauplius | content.js | 1664 | — | en-US / ar-EG | 3 |
| النيماتودا / Nematoda | content.js | 1197 | — | en-US / ar-EG | 45 |
| علم النيماتودا / Nematology | content.js | 154 | — | en-US / ar-EG | 1 |
| نيوأسكارس / Neoascaris vitulorum | content.js | 1294 | — | en-US / ar-EG | 1 |
| النفريدات / Nephridia | content.js | 1465 | — | en-US / ar-EG | 8 |
| نيفريديا / Nephridia | content.js | 2863 | — | en-US / ar-EG | 7 |
| الأنبوب العصبي / Neural tube | content.js | 680 | — | en-US / ar-EG | 5 |
| البؤرة / Niche | content.js | 2259 | — | en-US / ar-EG | 7 |
| الغشاء الرامش / Nictitating membrane | content.js | 2088 | — | en-US / ar-EG | 2 |
| عقد رانفييه / Nodes of Ranvier | content.js | 2610 | — | en-US / ar-EG | 5 |
| الحبل الظهري / Notochord | content.js | 2032 | — | en-US / ar-EG | 12 |
| الغلاف النووي / Nuclear envelope | content.js | 527 | — | en-US / ar-EG | 6 |
| النيوكلويد / Nucleoid | content.js | 312 | — | en-US / ar-EG | 3 |
| النوية / Nucleolus | content.js | 528 | — | en-US / ar-EG | 10 |
| النيوكليوتيدة / Nucleotide | content.js | 530 | — | en-US / ar-EG | 3 |
| النواة / Nucleus | content.js | 526 | — | en-US / ar-EG | 76 |
| التغذية / Nutrition | content.js | 215 | — | en-US / ar-EG | 27 |
| الحورية / Nymph | content.js | 1733 | — | en-US / ar-EG | 4 |
| متطفل إجباري / Obligate parasite | content.js | 1402 | — | en-US / ar-EG | 1 |
| النتوء اللقمي / Occipital condyle | content.js | 2089 | — | en-US / ar-EG | 1 |
| العدسة الزيتية / Oil immersion lens | content.js | 2424 | — | en-US / ar-EG | 1 |
| الطائفة قليلات الأشواك / Oligochaeta | content.js | 1467 | — | en-US / ar-EG | 1 |
| الأونكوسفير / Onchosphere | content.js | 1152 | — | en-US / ar-EG | 1 |
| غطاء الخياشيم / Operculum | content.js | 3056 | — | en-US / ar-EG | 3 |
| المنطقة الخلفية / Opisthosoma | content.js | 1603 | — | en-US / ar-EG | 2 |
| الميزاب الفمي / Oral groove | content.js | 2682 | — | en-US / ar-EG | 2 |
| الممص الفمي / Oral sucker | content.js | 2717 | — | en-US / ar-EG | 3 |
| آثار الأعضاء / Organ rudiments | content.js | 679 | — | en-US / ar-EG | 2 |
| التعضي / Organization | content.js | 221 | — | en-US / ar-EG | 7 |
| نظام التعضية / Organization | content.js | 274 | — | en-US / ar-EG | 2 |
| الفوهة / Osculum | content.js | 981 | — | en-US / ar-EG | 6 |
| الاسموزية / Osmosis | content.js | 401 | — | en-US / ar-EG | 6 |
| الضغط الأسموزي / Osmotic pressure | content.js | 402 | — | en-US / ar-EG | 7 |
| الأسماك العظمية / Osteichthyes | content.js | 2037 | — | en-US / ar-EG | 4 |
| الثقوب الشهيقية / Ostia | content.js | 982 | — | en-US / ar-EG | 2 |
| علم الحفريات / Paleontology | content.js | 153 | — | en-US / ar-EG | 3 |
| الطفيل / Parasite | content.js | 2321 | — | en-US / ar-EG | 32 |
| النسيج البرانكيمي / Parenchyma | content.js | 1046 | — | en-US / ar-EG | 1 |
| العنق / Pedicel | content.js | 1794 | — | en-US / ar-EG | 2 |
| الملامس القدمية / Pedipalps | content.js | 1601 | — | en-US / ar-EG | 2 |
| البشرة الخارجية / Pellicle | content.js | 848 | — | en-US / ar-EG | 1 |
| غلاف الصدفة / Periostracum | content.js | 1920 | — | en-US / ar-EG | 1 |
| حول الفم / Peristomium | content.js | 1535 | — | en-US / ar-EG | 5 |
| طبق بتري / Petri dish | content.js | 2377 | — | en-US / ar-EG | 1 |
| البلعمة / Phagocytosis | content.js | 406 | — | en-US / ar-EG | 5 |
| الفتحات الخيشومية / Pharyngeal gill slits | content.js | 2034 | — | en-US / ar-EG | 1 |
| البلعوم / Pharynx | content.js | 2719 | — | en-US / ar-EG | 10 |
| التنقلية / Phoresis | content.js | 2324 | — | en-US / ar-EG | 1 |
| علم وظائف الأعضاء / Physiology | content.js | 156 | — | en-US / ar-EG | 2 |
| الشرب الخلوي / Pinocytosis | content.js | 407 | — | en-US / ar-EG | 2 |
| المشيمة / Placenta | content.js | 2191 | — | en-US / ar-EG | 3 |
| الغشاء البلازمي / Plasma membrane | content.js | 356 | — | en-US / ar-EG | 20 |
| تعدد الأنوية / Plasmotomy | content.js | 925 | — | en-US / ar-EG | 4 |
| المفلطحات / Platyhelminthes | content.js | 1045 | — | en-US / ar-EG | 20 |
| الطعوم السامة / Poison baits | content.js | 1968 | — | en-US / ar-EG | 4 |
| عديدات الأشواك / Polychaeta | content.js | 1468 | — | en-US / ar-EG | 3 |
| البوليبي / Polyp | content.js | 1042 | — | en-US / ar-EG | 5 |
| المساميات / Porifera | content.js | 980 | — | en-US / ar-EG | 2 |
| الخلايا الثقبية / Porocytes | content.js | 985 | — | en-US / ar-EG | 3 |
| نيماتودا مفترسة / Predaceous nematodes | content.js | 1401 | — | en-US / ar-EG | 1 |
| الطبقة المنشورية / Prismatic layer | content.js | 1921 | — | en-US / ar-EG | 2 |
| القطعة / Proglottid | content.js | 1149 | — | en-US / ar-EG | 14 |
| بدائية النواة / Prokaryotic | content.js | 310 | — | en-US / ar-EG | 8 |
| المنطقة الأمامية / Prosoma | content.js | 1602 | — | en-US / ar-EG | 4 |
| البروتوبلازم / Protoplasm | content.js | 275 | — | en-US / ar-EG | 3 |
| الثدييات الأولية / Prototheria | content.js | 2192 | — | en-US / ar-EG | 3 |
| الأوليات / Protozoa | content.js | 794 | — | en-US / ar-EG | 38 |
| القلوب الكاذبة / Pseud hearts | content.js | 1537 | — | en-US / ar-EG | 2 |
| التجويف الكاذب / Pseudocoel | content.js | 1198 | — | en-US / ar-EG | 2 |
| تجويف كاذب / Pseudocoelomata | content.js | 797 | — | en-US / ar-EG | 10 |
| الأرجل الكاذبة / Pseudopodia | content.js | 2644 | — | en-US / ar-EG | 11 |
| الأقدام الكاذبة / Pseudopodia | content.js | 853 | — | en-US / ar-EG | 9 |
| نسيج طبقي كاذب / Pseudostratified epithelium | content.js | 2471 | — | en-US / ar-EG | 1 |
| العذراء / Pupa | content.js | 1734 | — | en-US / ar-EG | 3 |
| التماثل الشعاعي / Radial symmetry | content.js | 790 | — | en-US / ar-EG | 4 |
| اللسان المبرد / Radula | content.js | 3017 | — | en-US / ar-EG | 5 |
| اله بشري / Radula | content.js | 1918 | — | en-US / ar-EG | 3 |
| الريديا / Redia | content.js | 1144 | — | en-US / ar-EG | 5 |
| التجديد / Regeneration | content.js | 227 | — | en-US / ar-EG | 3 |
| الخلية الإخراجية / Renette cell | content.js | 1202 | — | en-US / ar-EG | 1 |
| التكاثر / Reproduction | content.js | 219 | — | en-US / ar-EG | 30 |
| الزواحف / Reptilia | content.js | 2085 | — | en-US / ar-EG | 26 |
| التنفس / Respiration | content.js | 217 | — | en-US / ar-EG | 61 |
| الريبوسومات / Ribosomes | content.js | 474 | — | en-US / ar-EG | 15 |
| تعقد الجذور / Root knot | content.js | 1407 | — | en-US / ar-EG | 6 |
| التاج الشوكي / Rostellum | content.js | 2756 | — | en-US / ar-EG | 1 |
| الروستروم / Rostrum | content.js | 2976 | — | en-US / ar-EG | 2 |
| الكيبي المستدير / Sacculus rotundus | content.js | 3099 | — | en-US / ar-EG | 4 |
| نيماتودا مترممة / Saprophytic nematodes | content.js | 1400 | — | en-US / ar-EG | 1 |
| التغذية الرمية / Saprozoic nutrition | content.js | 862 | — | en-US / ar-EG | 1 |
| اللحميات / Sarcodina | content.js | 976 | — | en-US / ar-EG | 6 |
| اللحميات جذريات الأرجل / Sarcodina (Rhizopoda) | content.js | 987 | — | en-US / ar-EG | 2 |
| الغمد الميليني / Sarcolemma | content.js | 2501 | — | en-US / ar-EG | 8 |
| مشرط التشريح / Scalpel | content.js | 2378 | — | en-US / ar-EG | 1 |
| التشققي / Schizocoel | content.js | 799 | — | en-US / ar-EG | 2 |
| التمذر / Schizogony | content.js | 926 | — | en-US / ar-EG | 4 |
| الرأس / Scolex | content.js | 1150 | — | en-US / ar-EG | 64 |
| الرؤيس / Scolex | content.js | 2754 | — | en-US / ar-EG | 7 |
| الدرع / Scutum | content.js | 1856 | — | en-US / ar-EG | 4 |
| Phasmidia / Secernentea | content.js | 1205 | — | en-US / ar-EG | 4 |
| ثاليل القمح / Seed galls | content.js | 1408 | — | en-US / ar-EG | 5 |
| النفاذية الاختيارية / Selective permeability | content.js | 361 | — | en-US / ar-EG | 1 |
| شبه داخلي التطفل / Semi-endoparasite | content.js | 2826 | — | en-US / ar-EG | 1 |
| الحساسية / Sensitivity | content.js | 218 | — | en-US / ar-EG | 5 |
| أشعار / Setae | content.js | 2862 | — | en-US / ar-EG | 11 |
| نسيج طلائي بسيط / Simple epithelium | content.js | 2470 | — | en-US / ar-EG | 1 |
| المجمع الوريدي / Sinus venosus | content.js | 2086 | — | en-US / ar-EG | 2 |
| البزاقات / Slugs | content.js | 1965 | — | en-US / ar-EG | 7 |
| القواقع / Snails | content.js | 1966 | — | en-US / ar-EG | 16 |
| مضخة الصوديوم والبوتاسيوم / Sodium-potassium pump | content.js | 405 | — | en-US / ar-EG | 3 |
| النوع / Species | content.js | 731 | — | en-US / ar-EG | 49 |
| القابلات المنوية / Spermathecae | content.js | 1541 | — | en-US / ar-EG | 1 |
| المزرق / Spicule | content.js | 2793 | — | en-US / ar-EG | 6 |
| الغازلات / Spinnerets | content.js | 1795 | — | en-US / ar-EG | 4 |
| غازلون / Spinnerets | content.js | 2906 | — | en-US / ar-EG | 2 |
| الثغر التنفسي / Spiracle | content.js | 1735 | — | en-US / ar-EG | 2 |
| الصمام الحلزوني / Spiral valve | content.js | 2041 | — | en-US / ar-EG | 1 |
| الحوصلة الجرثومية / Sporocyst | content.js | 1143 | — | en-US / ar-EG | 1 |
| البوغيات / Sporozoa | content.js | 979 | — | en-US / ar-EG | 6 |
| البوغيات (الجرثوميات) / Sporozoa | content.js | 988 | — | en-US / ar-EG | 2 |
| حوصلة التوازن / Statocyst | content.js | 1926 | — | en-US / ar-EG | 1 |
| الرمح / Stylet | content.js | 1201 | — | en-US / ar-EG | 9 |
| الحامل السوطي / Stylophore | content.js | 1852 | — | en-US / ar-EG | 1 |
| تحت النوع / Subspecies | content.js | 735 | — | en-US / ar-EG | 4 |
| الممص / Sucker | content.js | 1141 | — | en-US / ar-EG | 17 |
| الممصات / Suckers | content.js | 3019 | — | en-US / ar-EG | 8 |
| المثانة الهوائية / Swim bladder | content.js | 2040 | — | en-US / ar-EG | 4 |
| التكافل / Symbiosis | content.js | 2323 | — | en-US / ar-EG | 6 |
| التماثل / Symmetry | content.js | 789 | — | en-US / ar-EG | 36 |
| نظائر سميات الأرجل / Symphyla | content.js | 1668 | — | en-US / ar-EG | 3 |
| المدمج الخلوي / Syncytium | content.js | 1406 | — | en-US / ar-EG | 1 |
| البيئة الجماعية / Synecology | content.js | 2257 | — | en-US / ar-EG | 2 |
| النشاط الطفيلي / Synergism | content.js | 2327 | — | en-US / ar-EG | 3 |
| التزاوج / Syngamy | content.js | 928 | — | en-US / ar-EG | 24 |
| النواة الجنينية / Synkaryon | content.js | 932 | — | en-US / ar-EG | 3 |
| الحنجرة الصوتية / Syrinx | content.js | 2147 | — | en-US / ar-EG | 1 |
| علم التصنيف / Taxonomy | content.js | 152 | — | en-US / ar-EG | 8 |
| الذنب / Telson | content.js | 1791 | — | en-US / ar-EG | 7 |
| الذيل / Telson | content.js | 1663 | — | en-US / ar-EG | 17 |
| تيلسون / Telson | content.js | 2978 | — | en-US / ar-EG | 2 |
| الرباعيات / Tetrads | content.js | 622 | — | en-US / ar-EG | 1 |
| الحلم العنكبوتي الأحمر / Tetranychus | content.js | 1853 | — | en-US / ar-EG | 3 |
| الهجرة الحرارية / Thermal Migration | content.js | 2262 | — | en-US / ar-EG | 2 |
| بروتينات عبر الغشاء / Trans-membrane proteins | content.js | 360 | — | en-US / ar-EG | 2 |
| نسيج انتقالي / Transitional epithelium | content.js | 2472 | — | en-US / ar-EG | 1 |
| التريكينلا / Trichinella spiralis | content.js | 1295 | — | en-US / ar-EG | 14 |
| الحويصلات اللاذعة / Trichocysts | content.js | 849 | — | en-US / ar-EG | 3 |
| RNA الناقل / tRNA | content.js | 533 | — | en-US / ar-EG | 2 |
| اليرقة المطوقة / Trochophore | content.js | 1470 | — | en-US / ar-EG | 1 |
| التربلاريا / Turbellaria | content.js | 1048 | — | en-US / ar-EG | 2 |
| التفلوسول / Typhlosole | content.js | 1536 | — | en-US / ar-EG | 4 |
| الغدة الزيتية / Uropygial gland | content.js | 3058 | — | en-US / ar-EG | 4 |
| الممص البطني / Ventral sucker | content.js | 2718 | — | en-US / ar-EG | 3 |
| الفقاريات / Vertebrata | content.js | 2035 | — | en-US / ar-EG | 18 |
| الحدبة الحشوية / Visceral hump | content.js | 1917 | — | en-US / ar-EG | 2 |
| قناة فولكمان / Volkmann's canal | content.js | 2571 | — | en-US / ar-EG | 2 |
| اللفة / Whorl | content.js | 1924 | — | en-US / ar-EG | 2 |

**عدد الصفوف:** 412 مصطلح فريد (من 439 مدخلًا في `terms:` بعد إزالة 27 مكررًا).

### بلوكات `def` ثنائية اللغة داخل الشرح

هذه ليست في قاموس المصطلحات، لكن نصّها يُقرأ ضمن قراءة الوحدة (عبر `blockText` → `t: "def" → "${ar}. ${x}"`).

| المصطلح كما كُتب | الملف | السطر | النص المرسل للصوت | lang | التكرار |
|---|---|---:|---|---|---:|
| علم الحيوان / Zoology | content.js | 125 | علم الحيوان. العلم الذي يختص بكل الحقائق والنظريات والقوانين المتصلة بحياة الحيوان: البناء، الوظائف، العادات، دورات الحياة، البيئة، الوراثة، والتصنيف. | ar-EG (fallback فقط) | 17 |
| الخلية / The Cell | content.js | 250 | الخلية. أصغر كتلة سيتوبلازمية لها التنظيم الأساسي وتؤدي الوظائف الأساسية، ولها غشاء خلوي وقدرة على التكاثر، بخلاف الفيروس. | ar-EG (fallback فقط) | 123 |
| النيوكليوتيدة / Nucleotide | content.js | 509 | النيوكليوتيدة. وحدة بناء الأحماض النووية، وتتكون من سكر خماسي وقاعدة نيتروجينية ومجموعة فوسفات. | ar-EG (fallback فقط) | 3 |
| علم التصنيف / Taxonomy | content.js | 699 | علم التصنيف. الفرع الذي يختص بتعريف ووصف وتسمية الأنواع المختلفة ووضعها في مجاميع تصنيفية حسب درجة قرابتها وتشابهها، ودراسة العلاقات بينها. | ar-EG (fallback فقط) | 8 |

## ٣) الترتيب والتكرار

- الترتيب في الجدول أعلاه أبجديًا حسب المصطلح الإنجليزي/اللاتيني (`en`) من A إلى Z، ثم بالعربية عند التساوي.
- إزالة التكرار تمت بمطابقة النص العربي حرفيًا كما يفعل `app.js` عند بناء `GLOSSARY` (السطور 103–116) و`gen_audio.py` عند بناء `load_terms` (السطور 51–61).
- حصيلة الحقول: 439 مدخل `terms:`، 412 اسمًا عربيًا فريدًا (وهو الرقم المعلَن في `promo.html:56`)، 417 زوجًا فريدًا `ar + en`، 397 نصًا إنجليزيًا/لاتينيًا فريدًا في حقل `en`، و57 `titleEn:` لعناوين الوحدات. لا يوجد `BOOK.glossary` في `content.js`؛ الكود يتحقق منه في `app.js:111` فقط ولا شيء يضيفه.
- أكثر المصطلحات تكرارًا (حسب عدد الظهور الحرفي في `content.js`):

- `الخلية` — 123 مرة (Cell، سطر 273)
- `العائل` — 83 مرة (Host، سطر 2322)
- `النواة` — 76 مرة (Nucleus، سطر 526)
- `الطيور` — 75 مرة (Aves، سطر 2143)
- `الهضم` — 75 مرة (Digestion، سطر 223)
- `الرأس` — 64 مرة (Scolex، سطر 1150)
- `التنفس` — 61 مرة (Respiration، سطر 217)
- `الثدييات` — 53 مرة (Mammalia، سطر 2187)
- `الحلقيات` — 49 مرة (Annelida، سطر 1464)
- `النوع` — 49 مرة (Species، سطر 731)
- `الإخراج` — 47 مرة (Excretion، سطر 230)
- `الرخويات` — 46 مرة (Mollusca، سطر 1915)

## ٤) قاموس النطق / الاستبدال الموجود في الكود

**يوجد** استبدال على مستويين في `app.js` (كلاهما يغيّر النص المكتوب إلى نص آخر قبل تشغيل الملفات):

### أ) خريطة الأسماء الشائعة `TERM_ALIASES` — `app.js` السطور 138–147

```js
/* أسماء شائعة تفتح نفس ملفات المصطلح الموجودة بدون ملفات صوت جديدة */
const TERM_ALIASES = {
  'علم الحيوان': 'علم الحيوان الزراعي',
  'البيولوجيا': 'علم الحياة',
  'علم البيولوجي': 'علم الحياة',
  'البيولوجي': 'علم الحياة'
};
Object.entries(TERM_ALIASES).forEach(([alias, key]) => {
  if (termMap.has(key) && !termMap.has(alias)) termMap.set(alias, termMap.get(key));
});
```

| النص المكتوب (الذي يضغط عليه المستخدم) | النص الذي يُنطق فعليًا (ملفات المصطلح المستهدف) | الملف:السطر |
|---|---|---|
| علم الحيوان | علم الحيوان الزراعي / Agricultural Zoology | app.js:140–144 |
| البيولوجيا | علم الحياة / Biology | app.js:140–144 |
| علم البيولوجي | علم الحياة / Biology | app.js:140–144 |
| البيولوجي | علم الحياة / Biology | app.js:140–144 |

### ب) إسقاط الكلمات المفردة `wordVotes` — `app.js` السطور 120–136

```js
/* كل كلمة داخل المصطلح ليها نفس المعنى الإنجليزي للمصطلح كامل */
const WORD_STOP = new Set(['علم','من','في','على','إلى','عن','مع','كل','هذا','هذه','ذلك','بين','بعد','قبل','التي','الذي','الذين','غير','أو','و','ب','ل','ك']);
const wordVotes = new Map();
GLOSSARY.forEach(t => {
  if (!t.ar) return;
  (t.ar.trim().split(/\s+/)).forEach(w => {
    if (w.length < 3 || !/[\u0600-\u06FF]/.test(w) || WORD_STOP.has(w)) return;
    if (termMap.has(w)) return;
    if (!wordVotes.has(w)) wordVotes.set(w, new Map());
    const v = wordVotes.get(w);
    v.set(t.ar.trim(), (v.get(t.ar.trim()) || 0) + 1);
  });
});
wordVotes.forEach((votes, w) => {
  const best = Array.from(votes.entries()).sort((a, b) => b[1] - a[1] || a[0].length - b[0].length)[0][0];
  termMap.set(w, termMap.get(best));
});
```

عدد الكلمات المفردة التي أُسقطت إلى مصطلح مختلف: **364**. أمثلة (النص المكتوب ← النص المنطوق فعليًا):

| الكلمة المكتوبة | المصطلح الذي يُنطق بدلًا منها | الإنجليزي المنطوق | الملف:السطر |
|---|---|---|---|
| الحيوان | علم سلوك الحيوان | Animal Behavior | app.js:120–136 |
| الزراعي | علم الحيوان الزراعي | Agricultural Zoology | app.js:120–136 |
| النظام | النظام البيئي | Ecosystem | app.js:120–136 |
| البيئي | النظام البيئي | Ecosystem | app.js:120–136 |
| التوازن | حوصلة التوازن | Statocyst | app.js:120–136 |
| الطبيعي | التوازن الطبيعي | Natural balance | app.js:120–136 |
| السلسلة | السلسلة الغذائية | Food chain | app.js:120–136 |
| الغذائية | الفجوة الغذائية | Food vacuole | app.js:120–136 |
| الأنسجة | علم الأنسجة | Histology | app.js:120–136 |
| الأجنة | علم الأجنة | Embryology | app.js:120–136 |
| التصنيف | علم التصنيف | Taxonomy | app.js:120–136 |
| الحفريات | علم الحفريات | Paleontology | app.js:120–136 |
| الشكل | الشكل والحجم | Form and Size | app.js:120–136 |
| والتركيب | علم الشكل والتركيب | Morphology | app.js:120–136 |
| وظائف | علم وظائف الأعضاء | Physiology | app.js:120–136 |
| الأعضاء | آثار الأعضاء | Organ rudiments | app.js:120–136 |
| الوراثة | علم الوراثة | Genetics | app.js:120–136 |
| سلوك | علم سلوك الحيوان | Animal Behavior | app.js:120–136 |
| بيئة | علم بيئة الحيوان | Animal Ecology | app.js:120–136 |
| التوزيع | علم التوزيع الجغرافي | Animal Zoogeography | app.js:120–136 |
| الجغرافي | علم التوزيع الجغرافي | Animal Zoogeography | app.js:120–136 |
| مظاهر | مظاهر الحياة | Manifestations of life | app.js:120–136 |
| والحجم | الشكل والحجم | Form and Size | app.js:120–136 |
| التمثيل | التمثيل الغذائي | Metabolism | app.js:120–136 |
| الغذائي | التمثيل الغذائي | Metabolism | app.js:120–136 |
| نظام | نظام التعضية | Organization | app.js:120–136 |
| التعضية | نظام التعضية | Organization | app.js:120–136 |
| النظرية | النظرية الخلوية | Cell Theory | app.js:120–136 |
| الخلوية | النظرية الخلوية | Cell Theory | app.js:120–136 |
| المجهر | المجهر الضوئي | Light microscope | app.js:120–136 |
| الضوئي | المجهر الضوئي | Light microscope | app.js:120–136 |
| الإلكتروني | المجهر الإلكتروني | Electron microscope | app.js:120–136 |
| بدائية | بدائية النواة | Prokaryotic | app.js:120–136 |
| حقيقية | حقيقية النواة | Eukaryotic | app.js:120–136 |
| الغشاء | الغشاء الرامش | Nictitating membrane | app.js:120–136 |
| البلازمي | الغشاء البلازمي | Plasma membrane | app.js:120–136 |
| مزدوجة | مزدوجة القطبية | Amphipathic | app.js:120–136 |
| القطبية | مزدوجة القطبية | Amphipathic | app.js:120–136 |
| النموذج | النموذج الفسيفسائي السائل | Fluid mosaic model | app.js:120–136 |
| الفسيفسائي | النموذج الفسيفسائي السائل | Fluid mosaic model | app.js:120–136 |

_(الأمثلة أعلاه أول ٤٠ من أصل 364؛ القاعدة مطبّقة على كل الكلمات في المصطلحات.)_

**قاموس نطق ثابت بالمعنى التقليدي (نص → نص نطقي مكتوب صراحةً، أو تعديل على النص قبل TTS): غير موجود.** الموجود هو خريطتا الإسقاط أعلاه + دالة `slug()` لتسمية الملفات فقط. لا يوجد أي `replace()` يغيّر التهجئة أو يشكّل الحروف أو يترجم اللاتيني قبل إرساله للصوت؛ كذلك `tools/gen_audio.py` يمرّر `ar`/`en`/`def` كما هي إلى `edge_tts.Communicate`.

### ج) الأسماء العلمية اللاتينية/الإنجليزية داخل نصوص الشرح (خارج حقول `en:`)

هذه أسماء ثنائية/تصنيفية مكتوبة داخل `blocks` ولا تظهر كمدخلات `terms:`، لذلك **لا يوجد لها ملفات `term-*` مستقلة**. تُقرأ ضمن قراءة الوحدة: ملف `audio/<unit>-<block>.mp3` إن وُجد، وإلا يقرأها `speakFallback` بصوت `ar-EG` — وهذا هو سبب نطقها اللاتيني الخاطئ في الغالب. النص المرسل للصوت هو النص كما كُتب (لا استبدال).

| الاسم العلمي | الملف | السطر(ون) | التكرار | النص المرسل للصوت | lang / المسار |
|---|---|---:|---:|---|---|
| `Allolobophora caliginosa` | content.js | 1454، 1488 | 2 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Amoeba proteus` | content.js | 2633 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Anguina tritici` | content.js | 1370 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Armadillidium vulgare` | content.js | 1642 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Columba livia` | content.js | 3032، 3041 | 2 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Columba livia domestica` | content.js | 3041 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Dicrocoelium lanceolatum` | content.js | 1098 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Euglena acus` | content.js | 2661 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Fasciola gigantica` | content.js | 1073 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Fasciola hepatica` | content.js | 3435، 3489 | 2 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Haemonchus contortus` | content.js | 1276، 1298، 1306 | 3 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Heterophyes heterophyes` | content.js | 1098، 1099 | 2 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Histomonas meleagridis` | content.js | 917 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Ixodes ricinus` | content.js | 1843 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Neoascaris vitulorum` | content.js | 1224، 1294 | 2 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Oniscus asellus` | content.js | 1642 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Paramecium aurelia` | content.js | 895 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Paramecium caudatum` | content.js | 2668 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Pasteuria penetrans` | content.js | 915 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Periplaneta americana` | content.js | 1691 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Pirenella conica` | content.js | 3002 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Plasmodiophora brassicae` | content.js | 914، 940 | 2 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Plasmodium bubalis` | content.js | 918 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Porcellio scaber` | content.js | 1642 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Schistosoma bovis` | content.js | 1109، 3447، 4022 | 3 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Syngamus trachea` | content.js | 1257، 1297، 1305 | 3 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Taenia solium` | content.js | 1121 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `T. saginata` | content.js | 1121 | 1 | كما كُتب (صيغة مختصرة) | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Tetranychus urticae` | content.js | 1828 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Trichinella spiralis` | content.js | 1241، 1295، 2815، 3426 | 4 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Trichomonas hominis` | content.js | 823 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Trypanosoma gambiense` | content.js | 1692 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Turdus migratorius` | content.js | 709، 742 | 2 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Tylenchulus semipenetrans` | content.js | 2807، 2809، 2831، 3140 | 4 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Phasmidia` | content.js | 1189 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Aphasmidia` | content.js | 1189 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Secernentea` | content.js | 1205 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |
| `Adenophorea` | content.js | 1206 | 1 | كما كُتب | ar-EG (fallback) / `audio/<unit>-<block>.mp3` |

> ملاحظة: `Aphasmidia / Adenophorea` يظهر أيضًا كحقل `en:` في الجدول الرئيسي عند `content.js:1206` (المصطلح العربي `Aphasmidia / Adenophorea`)، فله ملفات `term-*`؛ أما بقية الأسماء في هذا الجدول فتُقرأ فقط ضمن نص الوحدة.

## ٥) ملاحظات تساعد في تتبّع النطق الخاطئ

- الملف الإنجليزي يُسمّى باسم عربي مُslugned: مثال `audio/term-en-الخلية.mp3` يحتوي كلمة `The Cell` بصوت `en-US-AriaNeural`، وليس الاسم العربي. فأي تعديل على `en` في `content.js` دون إعادة توليد الملف لا يغيّر الصوت.
- قراءة الوحدة (الزرار «استمع للوحدة») تستخدم MP3 جاهزًا لكل block؛ والـ fallback يقرأ كل النص بصوت عربي `ar-EG`، وهو ما يفسّر نطق الكلمات اللاتينية/الإنجليزية المدمجة داخل الشرح بشكل خاطئ.
- لا توجد إشارة `lang` على عناصر HTML الخاصة بالمصطلحات في `content.js`؛ اللغة الوحيدة المضبوطة صراحةً في الكود هي `ttsUtter.lang = "ar-EG"` (app.js:1226). بقية اللغة تُحدد من صوت الملف MP3 في `gen_audio.py`.
- **العربية المشكّلة:** لا يوجد أي مصطلح عربي من مدخلات `terms:` يحتوي تشكيلًا (tashkeel) في حقل `ar`، ولا في `en` ولا في بلوكات `def`. التشكيل موجود في **44 حقل `def:`** داخل مدخلات `terms:` (يُنطق كما هو في `term-def-*.mp3`)، وفي 417 سطرًا من `content.js` ضمن الشرح والخطة والأسئلة. لا يُشطب التشكيل ولا يُضاف في أي دالة؛ `slug()` لا تمسّه. التشكيل ليس جزءًا من أسماء ملفات الصوت لأن الملفات تُسمى من `ar` غير المشكّل.
- عدد ملفات الصوت في `audio/`: 1818 MP3 — 582 ملف وحدة (`u01-0.mp3` … `u57-…`) + 412 `term-en-*` + 412 `term-*` + 412 `term-def-*`. لا توجد أداة في المشروع تولّد ملفات الوحدات.
- دوال `showTerm()` (app.js:600–617) تحتوي زر نطق لكنها **غير مستدعاة** في أي مكان — الكود ميت ولا يؤثر على النطق.
- لا يوجد صوت في اختبارات الوحدة/اليوم/الشامل ولا في الامتحانات السابقة ولا في الجزء العملي؛ الصوت موجود فقط في قراءة الوحدة ونطق المصطلحات (القاموس/البطاقات/النصوص المرتبطة).
