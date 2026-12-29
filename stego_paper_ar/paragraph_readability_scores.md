# Arabic Thesis Paragraph Readability Scores — v2 (1–10)

Updated readability audit of all **344** active Arabic prose paragraphs in `stego_paper_ar` after rewriting all 11 critical (`9–10/10`) paragraphs through adversarial Gemini Neon writers & critics. Unchanged paragraphs (304) retain their v1 **GPT-6.1 Terra** scores; all 40 newly expanded/revised paragraphs were independently re-scored by **GPT-6.1 Terra** on the exact same rubric.

## Overall Summary (v1 -> v2)

- **Paragraphs scored:** 344 (was 316)
- **Mean / Median / Range:** 4.92 (was 5.09) / 5.0 (was 5.0) / 1–8 (was 1–10)
- **Critical paragraphs (score 9–10):** **0** (was 11 — **100% eliminated**)
- **Very hard paragraphs (score >= 8):** 28 (was 39)
- **Hard paragraphs (score >= 7):** 78 (22.7%, was 84 / 26.6%)

## Current Worst 5 Paragraphs

### 1. P101 — `sections/methodology.tex:26–30` (Score: **8/10**)
- **Section:** الفكرة العامة ومكونات النظام ومراحل العمل
- **Length:** 835 Arabic chars
- **Reason:** A long component inventory, formula and multiple caveats about model settings make this a dense multi-purpose paragraph.

### 2. P047 — `sections/related_work.tex:13–13` (Score: **8/10**)
- **Section:** تمهيد ونطاق المراجعة المنهجية
- **Length:** 783 Arabic chars
- **Reason:** A long paragraph combines search sources, selection criteria, screening stages and analysis axes; five English database names interrupt the Arabic flow.

### 3. P310 — `sections/conclusion.tex:4–4` (Score: **8/10**)
- **Section:** خلاصات البحث وآفاقه المستقبلية
- **Length:** 729 Arabic chars
- **Reason:** Two long sentences compress the research problem, method and many evaluation stages, with several embedded chapter references.

### 4. P123 — `sections/methodology.tex:73–74` (Score: **8/10**)
- **Section:** بناء الوثائق وقائمة موضوعات التعليق
- **Length:** 712 Arabic chars
- **Reason:** Several procedural stages, five numerical settings and an explanatory parenthesis accumulate in a long paragraph; «المناقشة» conflicts with the guide.

### 5. P247 — `sections/evaluation.tex:239–239` (Score: **8/10**)
- **Section:** التحقق من قابلية إعادة بناء القوائم وتوافق سلسلة الرد
- **Length:** 708 Arabic chars
- **Reason:** A long procedural account combines nested qualifications, several numeric limits, an English model name, and a final parenthetical caveat.

## Per-Section Breakdown

| File | Paragraphs | Mean | Median | Max | Score ≥ 7 | Score ≥ 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `sections/abstract.tex` | 6 | 5.00 | 5.0 | 7 | 2 | 0 |
| `sections/introduction.tex` | 22 | 4.05 | 4.0 | 6 | 0 | 0 |
| `sections/background.tex` | 15 | 4.33 | 4.0 | 7 | 1 | 0 |
| `sections/related_work.tex` | 55 | 4.56 | 4.0 | 8 | 8 | 4 |
| `sections/methodology.tex` | 51 | 4.41 | 4.0 | 8 | 9 | 6 |
| `sections/multicomment.tex` | 15 | 5.67 | 6.0 | 8 | 3 | 1 |
| `sections/implementation.tex` | 21 | 5.67 | 6.0 | 8 | 7 | 2 |
| `sections/receiver_operation.tex` | 10 | 4.80 | 5.0 | 8 | 2 | 1 |
| `sections/multicomment_example.tex` | 9 | 5.56 | 5.0 | 8 | 4 | 1 |
| `sections/evaluation.tex` | 60 | 5.62 | 6.0 | 8 | 18 | 6 |
| `sections/datasets.tex` | 8 | 6.12 | 6.5 | 8 | 4 | 1 |
| `sections/experiment_setup.tex` | 4 | 6.25 | 6.0 | 8 | 2 | 1 |
| `sections/prompt_ablation.tex` | 14 | 4.21 | 4.5 | 7 | 3 | 0 |
| `sections/fresh_archive.tex` | 13 | 5.69 | 6.0 | 8 | 6 | 1 |
| `sections/research_answers.tex` | 6 | 5.33 | 6.0 | 8 | 3 | 1 |
| `sections/conclusion.tex` | 35 | 4.43 | 5.0 | 8 | 6 | 3 |

## All 344 Paragraphs (Ranked Hardest to Easiest)

| Rank | ID | Score | Updated | File & Lines | Section | Arabic Chars | Reason |
| ---: | --- | ---: | :---: | --- | --- | ---: | --- |
| 1 | P101 | **8** |  | `sections/methodology.tex:26–30` | الفكرة العامة ومكونات النظام ومراحل العمل | 835 | A long component inventory, formula and multiple caveats about model settings make this a dense multi-purpose paragraph. |
| 2 | P047 | **8** |  | `sections/related_work.tex:13–13` | تمهيد ونطاق المراجعة المنهجية | 783 | A long paragraph combines search sources, selection criteria, screening stages and analysis axes; five English database names interrupt the Arabic flow. |
| 3 | P310 | **8** |  | `sections/conclusion.tex:4–4` | خلاصات البحث وآفاقه المستقبلية | 729 | Two long sentences compress the research problem, method and many evaluation stages, with several embedded chapter references. |
| 4 | P123 | **8** |  | `sections/methodology.tex:73–74` | بناء الوثائق وقائمة موضوعات التعليق | 712 | Several procedural stages, five numerical settings and an explanatory parenthesis accumulate in a long paragraph; «المناقشة» conflicts with the guide. |
| 5 | P247 | **8** |  | `sections/evaluation.tex:239–239` | التحقق من قابلية إعادة بناء القوائم وتوافق سلسلة الرد | 708 | A long procedural account combines nested qualifications, several numeric limits, an English model name, and a final parenthetical caveat. |
| 6 | P195 | **8** |  | `sections/receiver_operation.tex:27–27` | اختبار المكونات وتجارب استخراج الرسائل الكاملة | 704 | A long paragraph enumerates many component tests and three levels of verification, then adds a separate future-work caveat. |
| 7 | P094 | **8** |  | `sections/related_work.tex:367–367` | حواجز التجزئة الرمزية | 701 | A long technical example mixes several English tokens and method names with an inserted explanation of two embedding layers. |
| 8 | P134 | **8** |  | `sections/methodology.tex:137–141` | التضمين ثنائي الطبقة: اختيار موضع الرد وموضوع التعليق | 683 | A long mathematical explanation combines a formula, numeric example, modulo caveat, and several distinct capacity qualifications. |
| 9 | P292 | **8** |  | `sections/fresh_archive.tex:9–9` | بروتوكول المحاكاة المستقلة من الأرشيف | 657 | A long procedural account stacks separate fetches, timing filters, exclusions, and a detailed historical file-organization caveat. |
| 10 | P276 | **8** |  | `sections/experiment_setup.tex:36–36` | إعدادات التجارب ومسار التقييم | 645 | A long paragraph combines instruction packages, judge settings, references, and a dense list of cost-accounting caveats. |
| 11 | P306 | **8** |  | `sections/research_answers.tex:10–11` | الإجابة عن أسئلة البحث | 611 | A long question precedes multiple experimental conditions, ratios and a parenthetical exception, making comparisons difficult to track. |
| 12 | P154 | **8** |  | `sections/multicomment.tex:24–28` | تحضير الرسالة والتخطيط لعدد التعليقات | 603 | An equation and a long sequence of planning cases and numerical limits load several distinct conditions into one paragraph. |
| 13 | P213 | **8** |  | `sections/evaluation.tex:69–69` | اختيار الطريقة المرجعية وشروط المقارنة | 596 | The long comparison layers capacity mechanisms, a technical identifier, rounding details and several limits on interpretation. |
| 14 | P270 | **8** |  | `sections/datasets.tex:41–41` | الانتقال من جودة التعليق إلى استخراج الرسائل وإعادة البناء | 579 | The long description stacks sample composition, nested numerical qualifications, reuse conditions, and stopping rules. |
| 15 | P240 | **8** |  | `sections/evaluation.tex:195–195` | نجاح التوليد والقبول في تجربة تقييم جودة التعليقات | 552 | Numerous metrics, fractions, statistical notation, and extended parentheses accumulate across several comparisons, obscuring the main progression. |
| 16 | P121 | **8** |  | `sections/methodology.tex:69–69` | بناء الوثائق وقائمة موضوعات التعليق | 535 | Two modes, English labels, temporal caveats and a parenthetical qualification are packed into long sentences. |
| 17 | P088 | **8** |  | `sections/related_work.tex:318–318` | توظيف مصادر المعرفة الخارجية | 527 | Long comparative sentences combine several mechanisms, citations, an inserted example, and a shift to the proposed method. |
| 18 | P148 | **8** |  | `sections/methodology.tex:199–199` | شروط اختبار الاستخراج المستقل | 524 | Long sentences combine experimental conditions, private audit data, observer risks, and multiple scope exclusions. |
| 19 | P129 | **8** |  | `sections/methodology.tex:111–115` | إعداد نسخة متزامنة من تعليقات المنشور | 523 | Long procedural sentences combine several time variables, an equation, exclusions, and conditional cases. |
| 20 | P184 | **8** |  | `sections/implementation.tex:75–75` | إعداد النماذج وتحديد موضوع التعليق | 489 | Retry counts, experimental comparisons and strict rejection rules accumulate in a long sentence, followed by a defensive qualification of settings. |
| 21 | P215 | **8** |  | `sections/evaluation.tex:76–80` | تعريف المقاييس وطريقة حسابها | 467 | A formula, multiple numeric examples and symbols are followed by several qualifications distinguishing nominal capacity from reported results. |
| 22 | P065 | **8** |  | `sections/related_work.tex:159–159` | مقاييس التباعد الإحصائي | 460 | Several numerical examples, English dataset and method names, parentheses and qualifications make the comparison difficult to follow. |
| 23 | P252 | **8** |  | `sections/evaluation.tex:254–254` | استخراج مقتطفات المصادر باستخدام Qwen 3.5 9B | 416 | The long central sentence combines several frame counts, an em-dash qualification, a matching condition, and a parenthetical missing-record caveat. |
| 24 | P329 | **8** |  | `sections/conclusion.tex:47–47` | المساهمات العلمية وخلاصات البحث | 342 | A single long sentence combines the simulation setup, two policies, four ratios and multiple qualifications. |
| 25 | P325 | **8** |  | `sections/conclusion.tex:40–40` | المساهمات العلمية وخلاصات البحث | 318 | Many ratios, percentages and failure counts are embedded in long sentences and an em-dash interruption, obscuring the main result. |
| 26 | P199 | **8** |  | `sections/multicomment_example.tex:22–22` | ترويسة واحدة للرسالة كاملة عبر التعليقات السبعة | 316 | A dense sequence of bit counts, English bit strings and parenthetical qualifications makes the transport header difficult to track. |
| 27 | P176 | **8** |  | `sections/implementation.tex:37–37` | تمثيل الحمولة في الوحدة المشتركة | 259 | Six long English identifiers interrupt Arabic flow, while an em-dash insertion and a parenthesis qualify the same sentence. |
| 28 | P229 | **8** |  | `sections/evaluation.tex:133–133` | تقدير درجة الاشتباه في التوليد الآلي | 246 | Long English machine-readable labels interrupt the Arabic sentence, followed by several scores, acronyms, and a statistical qualification. |
| 29 | P005 | **7** |  | `sections/abstract.tex:36–36` | sections/abstract.tex | 679 | A long experimental summary combines several comparisons and outcomes; the densely qualified judge-selection sentence is particularly difficult to follow. |
| 30 | P136 | **7** |  | `sections/methodology.tex:154–154` | كتابة التعليق والتحقق الاستباقي لدى المرسل | 660 | Several long sentences combine the ambiguity problem, verification criteria, retries, and an implementation caveat. |
| 31 | P049 | **7** |  | `sections/related_work.tex:43–43` | أقرب الآليات وحدود المساهمة | 652 | Three distinct mechanisms are explained in dense, lengthy sentences with English names and multiple procedural steps. |
| 32 | P205 | **7** |  | `sections/evaluation.tex:4–4` | التقييم التجريبي | 642 | The lengthy chapter overview stacks sequential experiments and contrasts, with acronyms and a dashed qualification. |
| 33 | P006 | **7** |  | `sections/abstract.tex:38–38` | sections/abstract.tex | 621 | Several experimental conditions and findings accumulate before a long final contrast about available and distinguishable topics. |
| 34 | P095 | **7** |  | `sections/related_work.tex:371–371` | المفاضلة بين الصندوق الأبيض والصندوق الأسود | 596 | Long contrasts combine access conditions, a numerical example, an aside and an additional classification caveat; «الحيرة» conflicts with the guide. |
| 35 | P305 | **7** |  | `sections/research_answers.tex:7–8` | الإجابة عن أسئلة البحث | 576 | The question and answer combine a long inventory of shared settings with several parenthetical cross-references. |
| 36 | P267 | **7** |  | `sections/datasets.tex:33–33` | مقارنة التعليقات في سياقات مشتركة | 574 | Many numerical sample sizes and selection criteria compete with caveats and a further stratified sampling procedure. |
| 37 | P063 | **7** |  | `sections/related_work.tex:153–153` | مقياس الحيرة (Perplexity) | 567 | The extended explanation accumulates caveats and repeats «الحيرة», a term prohibited by the writing guide. |
| 38 | P265 | **7** |  | `sections/datasets.tex:5–5` | مصادر البيانات واختيار العينات وإعادة استخدامها | 555 | Two long sentences compare several dataset purposes, with a nested question and a lengthy parenthetical list. |
| 39 | P261 | **7** |  | `sections/evaluation.tex:289–290` | مناقشة صلاحية النتائج وقيود صحتها | 529 | Long contrasts combine different forms of assistance, simulation limits, and digital fingerprints; several qualifications interrupt the progression. |
| 40 | P212 | **7** |  | `sections/evaluation.tex:65–65` | اختيار الطريقة المرجعية وشروط المقارنة | 525 | Long comparative sentences combine implementation qualifications, English model names and a dashed speculative clause. |
| 41 | P271 | **7** |  | `sections/datasets.tex:42–42` | الانتقال من جودة التعليق إلى استخراج الرسائل وإعادة البناء | 494 | A lengthy comparison of overlapping samples includes multiple community names, counts, and parenthetical provenance details. |
| 42 | P275 | **7** |  | `sections/experiment_setup.tex:34–34` | إعدادات التجارب ومسار التقييم | 493 | Numerous hardware, model, and runtime identifiers interrupt Arabic flow across several qualified comparisons. |
| 43 | P315 | **7** |  | `sections/conclusion.tex:18–18` | المساهمات العلمية وخلاصات البحث | 486 | Long sentences combine nested conditions, a parenthetical document-source caveat and a dense list of synchronization and framing mechanisms; the prohibited discussion term conflicts with the terminology guide. |
| 44 | P300 | **7** |  | `sections/fresh_archive.tex:49–49` | تحليل نجاح الاستخراج وكلفة التوليد | 474 | Multiple policy counts and percentages, plus a parenthetical computational-cost caveat, crowd the result comparison. |
| 45 | P307 | **7** | v2 | `sections/research_answers.tex:13–14` | الإجابة عن أسئلة البحث | 467 | A long question precedes a dense answer with multiple metrics, percentages, and a p-value; the comparisons demand rereading. |
| 46 | P321 | **7** |  | `sections/conclusion.tex:32–32` | المساهمات العلمية وخلاصات البحث | 460 | The paragraph moves from interpretation to a second study, stacking qualifications, ratios and an English label in a lengthy final sentence. |
| 47 | P284 | **7** |  | `sections/prompt_ablation.tex:17–17` | العينة التشخيصية والأنماط السبعة للكتابة | 457 | Several model labels, nested descriptions of variants, and numerical totals load a lengthy comparison. |
| 48 | P239 | **7** |  | `sections/evaluation.tex:193–193` | نجاح التوليد والقبول في تجربة تقييم جودة التعليقات | 451 | Several experiment populations, acceptance counts, parentheses, and a final causal caveat compete for attention; «تشغيل» also conflicts with the preferred terminology for runs. |
| 49 | P172 | **7** |  | `sections/implementation.tex:19–19` | تدفق البيانات ومراحل التنفيذ | 448 | A long opening sentence stacks resource limits, numerical settings and a parenthetical qualification before moving to retry behavior. |
| 50 | P189 | **7** |  | `sections/receiver_operation.tex:11–11` | المشاهدات العامة والإعداد المشترك والبيانات الخاصة | 432 | A long list of settings and a parenthetical key condition precede a dense distinction between two structures and their matching requirements. |
| 51 | P149 | **7** |  | `sections/methodology.tex:224–224` | خاتمة الفصل | 429 | A very long opening sentence lists the whole methodology in nested stages before the chapter transition. |
| 52 | P299 | **7** |  | `sections/fresh_archive.tex:47–47` | تحليل نجاح الاستخراج وكلفة التوليد | 419 | A parenthetical cost allocation and a long interrupted sentence combine failure causes, a concrete example, and exclusions. |
| 53 | P151 | **7** |  | `sections/multicomment.tex:9–9` | رسالة واحدة تحملها عدة تعليقات | 403 | A long comparison embeds a citation, dashes, and a parenthetical exception while contrasting two transport paths. |
| 54 | P285 | **7** |  | `sections/prompt_ablation.tex:21–21` | إجراء التقييم ونتائج المقارنة | 392 | A long parenthesis distinguishes topic validation from full extraction and includes an additional exception before the judging procedure. |
| 55 | P178 | **7** |  | `sections/implementation.tex:41–41` | تمثيل الحمولة في الوحدة المشتركة | 390 | Implementation details, several numeric limits and parenthetical qualifications crowd a long sentence with English terms. |
| 56 | P177 | **7** |  | `sections/implementation.tex:40–40` | تمثيل الحمولة في الوحدة المشتركة | 386 | Binary values, a length limit and two parenthetical conditions interrupt a dense explanation of the representation. |
| 57 | P294 | **7** |  | `sections/fresh_archive.tex:15–15` | مقارنة نمطي الكتابة وسياسات اختيار الرد | 382 | Model labels and success ratios are followed by a long parenthetical exception and an additional denominator qualification. |
| 58 | P125 | **7** |  | `sections/methodology.tex:86–91` | بناء الوثائق وقائمة موضوعات التعليق | 376 | Multiple mathematical symbols and a displayed formula interrupt Arabic flow, followed by a long list of matching conditions. |
| 59 | P181 | **7** | v2 | `sections/implementation.tex:69–69` | إعداد النماذج وتحديد موضوع التعليق | 376 | A nested formula, repeated variables, thresholds, and several processing steps create substantial mathematical and reading density. |
| 60 | P249 | **7** |  | `sections/evaluation.tex:249–249` | استخراج مقتطفات المصادر باستخدام Qwen 3.5 9B | 375 | Multiple outcomes, denominators, confidence-interval figures, and a parenthetical qualification are packed into long sentences. |
| 61 | P298 | **7** |  | `sections/fresh_archive.tex:21–21` | مقارنة نمطي الكتابة وسياسات اختيار الرد | 374 | A long selection rule nests a technical similarity calculation inside two conditions, followed by tie-breaking rules. |
| 62 | P153 | **7** |  | `sections/multicomment.tex:15–22` | تحضير الرسالة والتخطيط لعدد التعليقات | 372 | Several variables, two equations, English technical labels, and nested definitions demand sustained attention. |
| 63 | P169 | **7** |  | `sections/implementation.tex:14–14` | تدفق البيانات ومراحل التنفيذ | 364 | Two numerical thresholds, repeated English format labels, and a parenthetical fallback crowd the operational explanation. |
| 64 | P203 | **7** | v2 | `sections/multicomment_example.tex:51–51` | من الاختيارات إلى النص ثم استخراج الرسالة بدقة | 363 | Seven numerical indices, multiple validation steps, and byte-level details make this long procedural account demanding. |
| 65 | P221 | **7** |  | `sections/evaluation.tex:99–100` | تقييم جودة التعليقات بنموذج لغة مستقل | 360 | The selection procedure and exclusions are compressed into a long sentence with many repeated counts and conditions, creating an audit-log feel. |
| 66 | P232 | **7** |  | `sections/evaluation.tex:141–141` | إسناد التعليق إلى محادثته الأصلية | 358 | Multiple fractions and percentages appear before and after an exclusion, forcing the reader to track two denominators and comparison sets. |
| 67 | P042 | **7** |  | `sections/background.tex:41–41` | نماذج اللغة الكبيرة في الإخفاء اللغوي التوليدي | 351 | The shift from the method to two evaluation axes packs parenthetical definitions and English metric names together; «الحيرة» also violates the terminology guide. |
| 68 | P241 | **7** |  | `sections/evaluation.tex:199–199` | مقارنة الطريقتين في التجربة الأولى | 327 | The setup combines a long English identifier, multiple sample counts, and a dense inline list of four English parameter settings. |
| 69 | P198 | **7** |  | `sections/multicomment_example.tex:10–18` | النصوص المصدرية وقائمة الموضوعات وتمثيل الرسالة | 314 | An English block quotation interrupts the Arabic narrative, followed by many byte counts, offsets and compression details. |
| 70 | P289 | **7** | v2 | `sections/prompt_ablation.tex:40–40` | إجراء التقييم ونتائج المقارنة | 314 | Several labeled conditions, ratios, comparison populations, and a parenthetical count make the result difficult to track. |
| 71 | P242 | **7** |  | `sections/evaluation.tex:201–201` | مقارنة الطريقتين في التجربة الأولى | 309 | The initial and revised failure classifications contain many counts and percentages, making the changed denominator difficult to follow. |
| 72 | P258 | **7** | v2 | `sections/evaluation.tex:275–275` | اختبار التطوير بحمولات مستقلة باستخدام GPT-6 Luna | 303 | Call counts, a parenthetical breakdown, timing, file format, and byte size create an inventory-like, numerically dense paragraph. |
| 73 | P251 | **7** |  | `sections/evaluation.tex:253–253` | استخراج مقتطفات المصادر باستخدام Qwen 3.5 9B | 294 | Three parallel reductions with percentages and parenthetical before-and-after counts create substantial numeric density despite a clear opening. |
| 74 | P069 | **7** |  | `sections/related_work.tex:174–178` | مقاييس السعة | 290 | The item combines a formula, variable definitions, a fixed-payload qualification and another symbolic expression in a dense passage. |
| 75 | P218 | **7** |  | `sections/evaluation.tex:87–91` | تعريف المقاييس وطريقة حسابها | 289 | A version identifier, weighted formula, numerical thresholds, and a literal regular expression interrupt the Arabic flow; the explanation packs several component definitions together. |
| 76 | P200 | **7** |  | `sections/multicomment_example.tex:24–24` | ترويسة واحدة للرسالة كاملة عبر التعليقات السبعة | 275 | Numerous counts and bit widths make the two long sentences demanding despite their sequential explanation. |
| 77 | P319 | **7** |  | `sections/conclusion.tex:28–28` | المساهمات العلمية وخلاصات البحث | 263 | Multiple paired percentages and means, a p-value and task conditions make the two sentences numerically dense. |
| 78 | P302 | **7** |  | `sections/fresh_archive.tex:55–55` | أثر الإيجاز في جودة الكتابة | 231 | Two numerical lists and parenthetical sample descriptions make the paired judging outcomes difficult to follow at a glance. |
| 79 | P100 | **6** |  | `sections/methodology.tex:9–9` | الفكرة العامة ومكونات النظام ومراحل العمل | 707 | The narrative is coherent but long, with an inserted qualification, several actor transitions and repeated «نقاش» terminology. |
| 80 | P048 | **6** |  | `sections/related_work.tex:15–15` | تمهيد ونطاق المراجعة المنهجية | 623 | Two conclusions and their implications are packed into long sentences with several parallel evaluation conditions. |
| 81 | P099 | **6** |  | `sections/methodology.tex:4–4` | المنهجية المقترحة | 564 | The chapter roadmap stacks many section references and methodological steps into long sentences. |
| 82 | P245 | **6** |  | `sections/evaluation.tex:234–234` | التحقق من قابلية إعادة بناء القوائم وتوافق سلسلة الرد | 557 | The conceptual distinction is useful but expressed through long parallel clauses and a procedural sentence listing several stages. |
| 83 | P272 | **6** |  | `sections/datasets.tex:47–47` | الاختبارات التشخيصية لعزل مواضع الإخفاق | 520 | Several diagnostic procedures, counts, and an inserted list of corruption cases crowd an otherwise logical progression. |
| 84 | P160 | **6** |  | `sections/multicomment.tex:63–63` | توليد التعليقات وإكمال الإطار الأخير وجمع الرسالة | 508 | The paragraph combines frame generation, failure handling, padding, and list scope, with several conditional clauses. |
| 85 | P237 | **6** |  | `sections/evaluation.tex:177–177` | ملاءمة أسلوب السياق | 502 | Several task outcomes and a possible explanation are packed into long sentences; the final methodological caveat adds another layer. |
| 86 | P165 | **6** |  | `sections/implementation.tex:4–4` | التنفيذ البرمجي | 486 | The chapter roadmap is clear but long and crowded with section references and successive topic lists. |
| 87 | P053 | **6** |  | `sections/related_work.tex:75–75` | حالة الأدبيات المنشورة | 480 | A lengthy survey lists many distinct approaches and contrasts, making the progression harder to retain despite clear connectors. |
| 88 | P052 | **6** |  | `sections/related_work.tex:73–73` | حالة الأدبيات المنشورة | 460 | Multiple model families, parenthetical fractions and competing reasons are packed into a multi-part comparison. |
| 89 | P260 | **6** |  | `sections/evaluation.tex:286–287` | مناقشة صلاحية النتائج وقيود صحتها | 460 | Several sampling and evaluation limitations appear in long sentences with qualifications and a model acronym, requiring careful tracking of which samples are compared. |
| 90 | P313 | **6** |  | `sections/conclusion.tex:14–14` | المساهمات العلمية وخلاصات البحث | 452 | The two findings are explicit, but the second sentence accumulates several contrasts and evaluation qualifications. |
| 91 | P097 | **6** |  | `sections/related_work.tex:377–377` | القيود الحاسوبية والتحديات غير المحلولة | 450 | Two long enumerations combine four research gaps with four examples, citations and a numerical result. |
| 92 | P210 | **6** |  | `sections/evaluation.tex:58–58` | اختيار الطريقة المرجعية وشروط المقارنة | 443 | Two long sentences compare several methodological dimensions, with a final parenthetical example and English name. |
| 93 | P161 | **6** |  | `sections/multicomment.tex:65–65` | توليد التعليقات وإكمال الإطار الأخير وجمع الرسالة | 441 | A long enumeration of rejection conditions and English acronym make the otherwise orderly receiver procedure dense. |
| 94 | P071 | **6** |  | `sections/related_work.tex:186–186` | مقاييس السعة | 440 | Several distinct sources of bias and comparison conditions are compressed into one substantial paragraph. |
| 95 | P208 | **6** |  | `sections/evaluation.tex:10–10` | التقييم التجريبي | 434 | A long contrast of different receiver assistance includes a parenthetical explanation and several technical conditions. |
| 96 | P050 | **6** |  | `sections/related_work.tex:45–45` | أقرب الآليات وحدود المساهمة | 430 | The first sentence stacks two embedding layers, shared-state conditions and a separate compression component before resolving. |
| 97 | P084 | **6** |  | `sections/related_work.tex:262–262` | تحديات وثغرات التقييم | 429 | A long numerical comparison combines several counts and evaluation categories before drawing its conclusion. |
| 98 | P175 | **6** |  | `sections/implementation.tex:35–35` | تمثيل الحمولة في الوحدة المشتركة | 422 | A long list of shared-module functions includes an abstract distinction between field widths, followed by another list of responsibilities. |
| 99 | P158 | **6** | v2 | `sections/multicomment.tex:57–57` | وظيفة حقول النقل وكلفتها | 416 | Two long sentences combine backward compatibility, integrity status, design choices, and caveats, requiring careful rereading. |
| 100 | P174 | **6** |  | `sections/implementation.tex:23–23` | تدفق البيانات ومراحل التنفيذ | 409 | Three experimental conditions and their different receiver inputs are compressed into one long sentence. |
| 101 | P137 | **6** |  | `sections/methodology.tex:165–165` | استخراج البتات لدى المستقبل | 403 | The contrast between layers is helpful, but the long final sentence stacks a parenthesis and several sequential actions. |
| 102 | P257 | **6** | v2 | `sections/evaluation.tex:273–273` | اختبار التطوير بحمولات مستقلة باستخدام GPT-6 Luna | 403 | A long account combines failure counts, candidate-list conditions, and different integrity outcomes in tightly packed sentences. |
| 103 | P266 | **6** |  | `sections/datasets.tex:31–31` | مقارنة التعليقات في سياقات مشتركة | 403 | Several counts and successive selection stages require careful tracking, and the final aggregation sentence is crowded. |
| 104 | P190 | **6** |  | `sections/receiver_operation.tex:12–12` | المشاهدات العامة والإعداد المشترك والبيانات الخاصة | 389 | The distinction between evaluation data and independent extraction is clear, but several conditions and actor responsibilities are packed together. |
| 105 | P173 | **6** |  | `sections/implementation.tex:21–21` | تدفق البيانات ومراحل التنفيذ | 378 | The lengthy comparison of two configurations has nested conditions and uses the discouraged term «نقاش». |
| 106 | P206 | **6** |  | `sections/evaluation.tex:6–6` | التقييم التجريبي | 362 | A long sentence maps three research questions to chapters and experiments, with repeated English question labels. |
| 107 | P046 | **6** |  | `sections/related_work.tex:11–11` | تمهيد ونطاق المراجعة المنهجية | 357 | The first sentence combines dates, a long list of English model names and citations before reaching the broader survey scope. |
| 108 | P226 | **6** |  | `sections/evaluation.tex:125–125` | اختيار التعليق الأقل شبها بكتابة البشر (J2) | 355 | The first sentence lists three options and several actions; subsequent percentages and the detailed randomization procedure add density. |
| 109 | P159 | **6** |  | `sections/multicomment.tex:59–59` | وظيفة حقول النقل وكلفتها | 354 | The CRC explanation is coherent but uses parentheses and dashes within a long sentence, followed by several security qualifications. |
| 110 | P341 | **6** |  | `sections/conclusion.tex:78–78` | الآفاق المستقبلية للبحث | 354 | The second sentence stacks many experimental controls and security evaluations after an earlier parenthetical and English acronym. |
| 111 | P324 | **6** | v2 | `sections/conclusion.tex:38–38` | المساهمات العلمية وخلاصات البحث | 351 | Several sample counts precede a long sentence combining a methodological limitation and the response to it. |
| 112 | P142 | **6** |  | `sections/methodology.tex:177–177` | تحضير الحمولة النصية وضغطها | 344 | Long sentences mix several raw configuration identifiers, an English acronym, and multiple protection claims. |
| 113 | P152 | **6** |  | `sections/multicomment.tex:13–13` | تحضير الرسالة والتخطيط لعدد التعليقات | 339 | A long procedural sentence embeds a three-part representation list, two English terms, and a separate transport qualification. |
| 114 | P168 | **6** |  | `sections/implementation.tex:13–13` | تدفق البيانات ومراحل التنفيذ | 317 | A long operational sequence combines service names, alternatives, filtering, parallel batch size, ordering, and hashes. |
| 115 | P238 | **6** |  | `sections/evaluation.tex:191–191` | نجاح التوليد والقبول في تجربة تقييم جودة التعليقات | 311 | A long enumeration of attempts and failure categories contains many counts and a parenthetical retry-budget comparison. |
| 116 | P236 | **6** | v2 | `sections/evaluation.tex:151–151` | ملاءمة أسلوب السياق | 301 | Multiple p-values, two tests, and a correction are closely packed; the statistical comparison requires careful tracking. |
| 117 | P227 | **6** |  | `sections/evaluation.tex:127–127` | اختيار التعليق الأقل شبها بكتابة البشر (J2) | 300 | The contrast is clear, but the long results sentence packs three percentages and three fractions alongside the English acronym. |
| 118 | P228 | **6** |  | `sections/evaluation.tex:131–131` | تقدير درجة الاشتباه في التوليد الآلي | 296 | Several parenthetical definitions, numerical endpoints, and English statistical names make the otherwise sequential explanation dense. |
| 119 | P244 | **6** |  | `sections/evaluation.tex:205–205` | مقارنة الطريقتين في التجربة الأولى | 286 | A lengthy parenthesis distinguishes two different uses of the same count, while several English metrics interrupt the results summary. |
| 120 | P330 | **6** |  | `sections/conclusion.tex:49–49` | المساهمات العلمية وخلاصات البحث | 275 | A long comparison sentence includes two percentages, English policy labels and several outcome qualifications. |
| 121 | P254 | **6** |  | `sections/evaluation.tex:267–267` | اختبار التطوير بحمولات مستقلة باستخدام GPT-6 Luna | 272 | The paragraph includes several payload sizes and frame limits, with English encoding terminology and two parentheses interrupting the explanation. |
| 122 | P295 | **6** |  | `sections/fresh_archive.tex:17–17` | مقارنة نمطي الكتابة وسياسات اختيار الرد | 267 | One long sentence combines two rounds, three policies, sample definitions, and multiple fixed conditions. |
| 123 | P225 | **6** |  | `sections/evaluation.tex:114–114` | تمييز التعليق المولد بين عشرة تعليقات (J1) | 262 | The illustrative comparison and sample-wide results combine multiple percentages, fractions, and an English acronym in long sentences. |
| 124 | P039 | **6** |  | `sections/background.tex:35–35` | نماذج اللغة الكبيرة في الإخفاء اللغوي التوليدي | 248 | Multiple English terms and parentheticals fragment the prose; «الضبط الدقيق» and «نص التعليمات» conflict with the preferred fine-tuning and prompt terminology. |
| 125 | P217 | **6** |  | `sections/evaluation.tex:82–86` | تعريف المقاييس وطريقة حسابها | 246 | The equation, several English metric names, and a qualification about the evaluation set add visual and conceptual density. The term «الحيرة» conflicts with the project terminology. |
| 126 | P022 | **6** |  | `sections/introduction.tex:59–60` | أسئلة البحث | 233 | A long question embeds an English expansion and acronym before asking about criteria and inferential limits. |
| 127 | P087 | **6** |  | `sections/related_work.tex:316–316` | توظيف مصادر المعرفة الخارجية | 223 | Two long sentences pack many English method names into Arabic prose, repeatedly interrupting reading flow. |
| 128 | P323 | **6** | v2 | `sections/conclusion.tex:36–36` | المساهمات العلمية وخلاصات البحث | 217 | The parenthetical sample description, numerous values, and English model and metric names crowd two sentences. |
| 129 | P075 | **6** | v2 | `sections/related_work.tex:216–216` | مقاييس السعة | 183 | Several systems, units, and a mathematical expression are packed into a long explanation; the distinction requires careful reading. |
| 130 | P326 | **6** |  | `sections/conclusion.tex:41–41` | المساهمات العلمية وخلاصات البحث | 155 | The concise comparison is weighed down by an English model name, several counts and a parenthetical exception. |
| 131 | P273 | **5** |  | `sections/experiment_setup.tex:4–4` | إعدادات التجارب ومسار التقييم | 582 | The roadmap is clear but long, and its final stage combines multiple purposes and conditions in one sentence. |
| 132 | P017 | **5** |  | `sections/introduction.tex:36–36` | هدف البحث وحدوده | 541 | The paragraph traces multiple procedural steps and includes several long sentences about list construction and verification. |
| 133 | P264 | **5** |  | `sections/evaluation.tex:301–301` | خاتمة الفصل | 520 | The chapter summary packs several experimental outcomes and distinctions into a long paragraph, though its sequence is explicit. |
| 134 | P028 | **5** |  | `sections/introduction.tex:75–75` | مخطط الرسالة | 516 | The seven-chapter roadmap is organized, but its length and repeated chapter transitions make it dense. |
| 135 | P246 | **5** |  | `sections/evaluation.tex:237–237` | التحقق من قابلية إعادة بناء القوائم وتوافق سلسلة الرد | 515 | A concrete example gives the argument a clear progression, although several long sentences and the term «نقاش» add friction. |
| 136 | P004 | **5** |  | `sections/abstract.tex:34–34` | sections/abstract.tex | 506 | The paragraph combines list construction, selection, ambiguity, verification, and extraction in a relatively long sequence. |
| 137 | P098 | **5** |  | `sections/related_work.tex:382–382` | خاتمة الفصل | 504 | The opening packs two contrasting limitations into one long sentence; an inserted phrase and English names add friction. |
| 138 | P045 | **5** |  | `sections/related_work.tex:9–9` | تمهيد ونطاق المراجعة المنهجية | 487 | The historical explanation is coherent, but long sentences accumulate examples, qualifications and a contrast. |
| 139 | P150 | **5** |  | `sections/multicomment.tex:7–7` | رسالة واحدة تحملها عدة تعليقات | 480 | A clear motivation is followed by multiple qualifications and English terms for the transport mode and frame. |
| 140 | P127 | **5** |  | `sections/methodology.tex:97–97` | بناء الوثائق وقائمة موضوعات التعليق | 467 | The tradeoff is explained logically, but the opening sentence combines several consequences and later adds a structural distinction. |
| 141 | P044 | **5** |  | `sections/related_work.tex:4–4` | الدراسة المرجعية | 457 | A long chapter roadmap combines many section references and a lengthy list of topics. |
| 142 | P091 | **5** |  | `sections/related_work.tex:357–357` | قابلية التعرض للهجمات ومخاوف الأمان | 429 | A long middle sentence lists several defenses and contrasts another approach; the opening and closing remain clear. |
| 143 | P090 | **5** |  | `sections/related_work.tex:353–353` | أثر PSIC والمفاضلة بين الطلاقة والتنوع | 409 | The contrast is clear, but the long sentences carry several consequences and use «الحيرة» for perplexity, contrary to the guide. |
| 144 | P166 | **5** |  | `sections/implementation.tex:9–9` | تدفق البيانات ومراحل التنفيذ | 401 | The two long sentences stack system components and verification details before introducing the list. |
| 145 | P126 | **5** |  | `sections/methodology.tex:93–94` | بناء الوثائق وقائمة موضوعات التعليق | 396 | The four-field inventory makes the first sentence long; the concrete example clarifies the definition despite an English label. |
| 146 | P032 | **5** |  | `sections/background.tex:13–13` | مفاهيم أساسية في الإخفاء اللغوي للمعلومات | 395 | Several procedural and theoretical ideas follow in one paragraph, with an English term interrupting the explanation. |
| 147 | P012 | **5** |  | `sections/introduction.tex:20–20` | دوافع ومبررات البحث | 391 | A long list item joins contextual reading, detection, and the proposed motivation; its semicolon introduces another embedded consequence. |
| 148 | P263 | **5** |  | `sections/evaluation.tex:296–297` | مناقشة صلاحية النتائج وقيود صحتها | 385 | Acronyms and an extended list of unmeasured conditions make the limitations moderately dense, despite a clear conclusion. |
| 149 | P002 | **5** |  | `sections/abstract.tex:30–30` | sections/abstract.tex | 381 | Several linked choices and references to first and second choices require attention; repeated «سلسلة» conflicts with the preferred terminology. |
| 150 | P141 | **5** |  | `sections/methodology.tex:172–172` | استخراج البتات لدى المستقبل | 381 | The two fallback cases and the contrast with sender validation require tracking several indices and conditions. |
| 151 | P015 | **5** |  | `sections/introduction.tex:29–29` | إشكالية البحث | 380 | Three distinct failure scenarios are crowded into the first sentence, followed by a list of corresponding mechanisms. |
| 152 | P009 | **5** |  | `sections/introduction.tex:10–10` | تمهيد | 379 | English terminology and acronyms interrupt the Arabic flow, while the final sentence joins multiple technical qualifications. |
| 153 | P197 | **5** |  | `sections/multicomment_example.tex:8–8` | النصوص المصدرية وقائمة الموضوعات وتمثيل الرسالة | 371 | The comparison is understandable, though numbers, an English quotation and a semicolon introduce some switching and density. |
| 154 | P185 | **5** |  | `sections/implementation.tex:83–83` | خاتمة الفصل | 368 | The chapter summary has a clear progression but stacks many stages and topics in a long opening sentence. |
| 155 | P029 | **5** |  | `sections/background.tex:4–4` | الخلفية العلمية | 367 | A lengthy chapter roadmap combines multiple technical topics and several cross-references. |
| 156 | P119 | **5** | v2 | `sections/methodology.tex:61–65` | بناء الوثائق وقائمة موضوعات التعليق | 366 | The formula and three variable definitions add density, although the sender?s sequence is explained logically. |
| 157 | P277 | **5** |  | `sections/prompt_ablation.tex:4–4` | مقارنة تعليمات الكتابة وعزل أثر مكوناتها | 362 | The opening sentence embeds a numerical comparison and a three-part question, but the purpose is clearly stated. |
| 158 | P156 | **5** | v2 | `sections/multicomment.tex:53–53` | وظيفة حقول النقل وكلفتها | 354 | The actor and purpose are clear, but the final long sentence repeats the absence of a visible marker and carries several qualifications. |
| 159 | P157 | **5** | v2 | `sections/multicomment.tex:55–55` | وظيفة حقول النقل وكلفتها | 350 | A clear sequence of receiver actions is weighed down by field names, symbols, and a long final enumeration. |
| 160 | P303 | **5** |  | `sections/fresh_archive.tex:57–57` | أثر الإيجاز في جودة الكتابة | 344 | A long opening sentence embeds an em-dash qualification; the two English policy names interrupt the concluding comparison. |
| 161 | P130 | **5** |  | `sections/methodology.tex:117–117` | إعداد نسخة متزامنة من تعليقات المنشور | 341 | The assumptions and limitation are clear, but the long second sentence stacks qualifications and uses awkward phrasing. |
| 162 | P290 | **5** |  | `sections/prompt_ablation.tex:43–43` | إجراء التقييم ونتائج المقارنة | 327 | A long contrast includes model labels and several counts, but the practical conclusion is explicit. |
| 163 | P086 | **5** |  | `sections/related_work.tex:314–314` | توظيف مصادر المعرفة الخارجية | 322 | A long second sentence enumerates four mechanisms and citations, although the opening states the topic clearly. |
| 164 | P054 | **5** |  | `sections/related_work.tex:77–77` | حالة الأدبيات المنشورة | 319 | The explanation of overlapping categories is clear, but parentheses, percentages and several English model names add visual switching. |
| 165 | P179 | **5** |  | `sections/implementation.tex:62–62` | تمثيل الحمولة في الوحدة المشتركة | 313 | The contrast is clear, but a long technical sentence combines overflow handling, modulo and reversibility. |
| 166 | P207 | **5** |  | `sections/evaluation.tex:8–8` | التقييم التجريبي | 312 | The comparison is explicit, but sample sizes, table references and qualifications make the middle sentence dense. |
| 167 | P192 | **5** |  | `sections/receiver_operation.tex:20–20` | من السياق الظاهر إلى الرسالة المستخرجة | 310 | The ordered steps are clear, but the long second sentence ends with a parenthetical distinction between field widths. |
| 168 | P262 | **5** |  | `sections/evaluation.tex:294–294` | مناقشة صلاحية النتائج وقيود صحتها | 302 | A long causal sentence includes a parenthetical comparison and two English abbreviations, though the concluding requirement is clear. |
| 169 | P293 | **5** |  | `sections/fresh_archive.tex:11–11` | بروتوكول المحاكاة المستقلة من الأرشيف | 296 | A long list of fixed settings and a parenthetical bit-count clarification add technical density to two sentences. |
| 170 | P061 | **5** |  | `sections/related_work.tex:120–120` | مجالات التطبيق | 295 | A long sentence combines the reason for inclusion with a qualification about watermarking objectives. |
| 171 | P164 | **5** | v2 | `sections/multicomment.tex:77–77` | حساب كلفة المثال ذي التعليقات السبعة | 294 | Numeric results and an interrupted opening sentence make the capacity calculation somewhat dense, despite a clear comparison. |
| 172 | P211 | **5** |  | `sections/evaluation.tex:60–60` | اختيار الطريقة المرجعية وشروط المقارنة | 294 | The two reasons are signposted, but the sentence extends into a lengthy qualification about multiple comparison criteria. |
| 173 | P327 | **5** |  | `sections/conclusion.tex:42–42` | المساهمات العلمية وخلاصات البحث | 292 | The example and conclusion are coherent, but a long first sentence combines several numeric constraints. |
| 174 | P122 | **5** |  | `sections/methodology.tex:71–71` | بناء الوثائق وقائمة موضوعات التعليق | 291 | The two objectives and attribution distinction are explicit, but the long sentences and parenthetical reference add density. |
| 175 | P248 | **5** |  | `sections/evaluation.tex:245–245` | استخراج الرسالة الكاملة لدى مستقبل مستقل | 289 | The opening question establishes the purpose clearly, but the long final sentence contains a parenthetical condition and two experimental branches. |
| 176 | P274 | **5** |  | `sections/experiment_setup.tex:13–13` | إعدادات التجارب ومسار التقييم | 287 | Several table references and a parenthetical explanation of attempt limits make the short setup paragraph somewhat busy. |
| 177 | P278 | **5** |  | `sections/prompt_ablation.tex:8–8` | العينة التشخيصية والأنماط السبعة للكتابة | 287 | Sampling counts and four detection strata create moderate density, followed by a clear description of controls. |
| 178 | P020 | **5** |  | `sections/introduction.tex:53–54` | أسئلة البحث | 286 | A multi-part question and its explanation stack several coordination requirements and two chapter references. |
| 179 | P171 | **5** |  | `sections/implementation.tex:16–16` | تدفق البيانات ومراحل التنفيذ | 282 | The long first sentence chains retrieval, reranking, and model selection; an inline output format adds a direction switch. |
| 180 | P021 | **5** |  | `sections/introduction.tex:56–57` | أسئلة البحث | 281 | The question combines sender success, receiver success, and failure causes; the explanation adds several processing stages. |
| 181 | P201 | **5** | v2 | `sections/multicomment_example.tex:41–41` | من الاختيارات إلى النص ثم استخراج الرسالة بدقة | 281 | The sequence is understandable, but binary strings, indices, and an interrupting clause increase visual and technical density. |
| 182 | P220 | **5** |  | `sections/evaluation.tex:97–97` | تقييم جودة التعليقات بنموذج لغة مستقل | 281 | The opening sentence embeds an English model name and a substantial parenthetical distinction; the second stacks several procedural details. |
| 183 | P231 | **5** |  | `sections/evaluation.tex:139–139` | إسناد التعليق إلى محادثته الأصلية | 280 | The procedural sequence is understandable, but several similar records, counts, and the English word prompt require careful tracking. |
| 184 | P269 | **5** |  | `sections/datasets.tex:40–40` | الانتقال من جودة التعليق إلى استخراج الرسائل وإعادة البناء | 269 | Several counts and English community names interrupt the explanation of two related diagnostic samples. |
| 185 | P343 | **5** |  | `sections/conclusion.tex:83–83` | الآفاق المستقبلية للبحث | 268 | A long sentence combines protocol requirements and a behavioral caveat, though the example clarifies the motivation. |
| 186 | P344 | **5** |  | `sections/conclusion.tex:86–86` | الآفاق المستقبلية للبحث | 268 | A single sentence contrasts the contribution with several conditions for reliable live deployment, creating moderate syntactic density. |
| 187 | P255 | **5** | v2 | `sections/evaluation.tex:269–269` | اختبار التطوير بحمولات مستقلة باستخدام GPT-6 Luna | 267 | The experiment is presented in order, but model names, settings, and a threshold make it moderately dense. |
| 188 | P334 | **5** |  | `sections/conclusion.tex:59–59` | حدود البحث وقيود صلاحية النتائج | 256 | The clear label helps, but a long chain of untested security and platform conditions requires careful tracking. |
| 189 | P196 | **5** |  | `sections/multicomment_example.tex:4–4` | مثال مسجل لرسالة واحدة عبر سبعة تعليقات | 255 | The purpose is clear, but the sentence includes a dashed time span and several qualifications about the experiment and inputs. |
| 190 | P194 | **5** |  | `sections/receiver_operation.tex:22–22` | من السياق الظاهر إلى الرسالة المستخرجة | 249 | A long sentence combines reversal, decompression, output and diagnostics before adding a qualification about comparison. |
| 191 | P253 | **5** |  | `sections/evaluation.tex:256–256` | استخراج مقتطفات المصادر باستخدام Qwen 3.5 9B | 247 | The contrast between frame and message success is clear, but the long final parenthesis adds a separate accounting qualification. |
| 192 | P333 | **5** | v2 | `sections/conclusion.tex:58–58` | حدود البحث وقيود صلاحية النتائج | 247 | A clear limitation is expressed in one long sentence with several successive conditions and an English platform name. |
| 193 | P191 | **5** |  | `sections/receiver_operation.tex:19–19` | من السياق الظاهر إلى الرسالة المستخرجة | 242 | Several preparation operations are compressed into one sentence, although the final sentence is direct. |
| 194 | P035 | **5** |  | `sections/background.tex:19–19` | مفاهيم أساسية في الإخفاء اللغوي للمعلومات | 241 | The explanation combines an acronym, a statistical contrast, and a long causal sentence; «الحيرة» conflicts with the approved metric terminology. |
| 195 | P064 | **5** |  | `sections/related_work.tex:157–157` | مقاييس التباعد الإحصائي | 241 | The comparison is logically structured, but full English names and repeated acronyms interrupt the Arabic prose. |
| 196 | P163 | **5** | v2 | `sections/multicomment.tex:71–75` | حساب كلفة المثال ذي التعليقات السبعة | 233 | The displayed calculation helps organization, though several quantities and field names must be tracked across the prose. |
| 197 | P308 | **5** | v2 | `sections/research_answers.tex:16–16` | الإجابة عن أسئلة البحث | 233 | The two evaluation settings are distinguishable, but several percentages and an English metric create numerical density. |
| 198 | P332 | **5** |  | `sections/conclusion.tex:57–57` | حدود البحث وقيود صلاحية النتائج | 228 | The labeled limitation is understandable, but a long sentence combines sampling conditions, model dependence and two caveats. |
| 199 | P288 | **5** | v2 | `sections/prompt_ablation.tex:39–39` | إجراء التقييم ونتائج المقارنة | 226 | The contrast is coherent, but condition labels, a parenthetical count comparison, and a long concluding distinction add density. |
| 200 | P143 | **5** |  | `sections/methodology.tex:179–179` | تحضير الحمولة النصية وضغطها | 216 | The ordering is explicit, but a parenthesis and a dash-enclosed qualification interrupt the procedural sentence. |
| 201 | P162 | **5** | v2 | `sections/multicomment.tex:69–69` | حساب كلفة المثال ذي التعليقات السبعة | 215 | The example is logically introduced, but several values, symbols, and an English coding name crowd the explanation. |
| 202 | P235 | **5** | v2 | `sections/evaluation.tex:149–149` | ملاءمة أسلوب السياق | 207 | Several means and counts are packed into two sentences, requiring attention to which comparison each number describes. |
| 203 | P243 | **5** |  | `sections/evaluation.tex:203–203` | مقارنة الطريقتين في التجربة الأولى | 200 | Two sentences communicate the data limitation directly, but multiple counts and the discouraged term «الحيرة» add friction. |
| 204 | P027 | **5** |  | `sections/introduction.tex:70–70` | المساهمات الرئيسية | 172 | Several numerical samples, comparison types, and qualifications are compressed into one sentence with an acronym. |
| 205 | P296 | **5** |  | `sections/fresh_archive.tex:19–19` | مقارنة نمطي الكتابة وسياسات اختيار الرد | 157 | The stop condition and parenthetical treatment of rejected calls require careful tracking despite the concise item. |
| 206 | P320 | **5** |  | `sections/conclusion.tex:29–29` | المساهمات العلمية وخلاصات البحث | 143 | The contrast is direct but several percentages and an English metric acronym interrupt the Arabic flow. |
| 207 | P222 | **5** |  | `sections/evaluation.tex:102–102` | تقييم جودة التعليقات بنموذج لغة مستقل | 124 | The purpose is clear, but an English title, two identifiers, and a parenthetical appendix reference interrupt the sentence. |
| 208 | P118 | **4** | v2 | `sections/methodology.tex:58–59` | بناء الوثائق وقائمة موضوعات التعليق | 421 | The steps and actors are clear, but the long example list and final sentence make the paragraph somewhat heavy. |
| 209 | P124 | **4** |  | `sections/methodology.tex:76–77` | بناء الوثائق وقائمة موضوعات التعليق | 407 | The contrast and three source groups are clear, though the sentence on references and tree structure is long. |
| 210 | P128 | **4** |  | `sections/methodology.tex:109–109` | إعداد نسخة متزامنة من تعليقات المنشور | 395 | Clear causal progression and named actors, though the central sentence chains several consequences. |
| 211 | P007 | **4** |  | `sections/introduction.tex:4–4` | المقدمة | 388 | The three numbered objectives provide structure, although each contains a cluster of related aims. |
| 212 | P093 | **4** |  | `sections/related_work.tex:363–363` | قيود السعة والسياق | 369 | The progression from topic drift to long payloads is clear, with moderately long sentences and one English acronym. |
| 213 | P135 | **4** |  | `sections/methodology.tex:152–152` | كتابة التعليق والتحقق الاستباقي لدى المرسل | 355 | The procedure is clear, though each sentence accumulates several inputs and qualifications. |
| 214 | P096 | **4** |  | `sections/related_work.tex:375–375` | القيود الحاسوبية والتحديات غير المحلولة | 348 | The sentences are moderately long and enumerate costs, but the examples and consequences follow a clear progression. |
| 215 | P013 | **4** |  | `sections/introduction.tex:21–21` | دوافع ومبررات البحث | 347 | The constraint and its implication are clear, with moderate technical abstraction and one acronym. |
| 216 | P291 | **4** |  | `sections/fresh_archive.tex:5–5` | إعادة بناء القوائم من الأرشيف وتحسين اختيار الرد | 341 | The objective and transition are clear, although the final sentence stacks independent reconstruction and two policy changes. |
| 217 | P117 | **4** |  | `sections/methodology.tex:56–56` | بناء الوثائق وقائمة موضوعات التعليق | 339 | Parallel statements explain each participant's need clearly, although the first sentence is long and uses «للنقاش». |
| 218 | P043 | **4** |  | `sections/background.tex:45–45` | خاتمة الفصل | 325 | The chapter summary has a long first sentence with several linked distinctions, but the progression remains clear. |
| 219 | P008 | **4** |  | `sections/introduction.tex:8–8` | تمهيد | 321 | The definition is direct, but the second sentence stacks a historical method, limitation, and statistical consequence. |
| 220 | P062 | **4** |  | `sections/related_work.tex:149–149` | ممارسات التقييم في الأدبيات | 321 | The evaluation caveat is clear but the first sentence stacks several varying conditions. |
| 221 | P014 | **4** |  | `sections/introduction.tex:27–27` | إشكالية البحث | 313 | The problem and coordination requirement are explicit, though the first sentence carries several technical conditions. |
| 222 | P186 | **4** |  | `sections/receiver_operation.tex:4–4` | عمل المستقبل وحدود مدخلاته | 313 | The receiver?s task and two stages are clear, with only moderate technical density and a cross-reference. |
| 223 | P033 | **4** |  | `sections/background.tex:15–15` | مفاهيم أساسية في الإخفاء اللغوي للمعلومات | 312 | The three evaluation dimensions are clearly enumerated, although the paragraph contains a long abstract sentence. |
| 224 | P147 | **4** |  | `sections/methodology.tex:185–185` | تحضير الحمولة النصية وضغطها | 309 | The progression is clear, though the paragraph combines fidelity, implementation detail, and multi-comment transport. |
| 225 | P233 | **4** | v2 | `sections/evaluation.tex:145–145` | ملاءمة أسلوب السياق | 307 | The judge?s procedure is clear, though a long list of stylistic features and an English field name add weight. |
| 226 | P316 | **4** |  | `sections/conclusion.tex:20–20` | المساهمات العلمية وخلاصات البحث | 303 | The contrast between embedding layers is clear, although the second sentence stacks several conditions and actions. |
| 227 | P041 | **4** |  | `sections/background.tex:39–39` | نماذج اللغة الكبيرة في الإخفاء اللغوي التوليدي | 302 | Two clear contrasts, though the second sentence stacks theoretical conditions and qualifications. |
| 228 | P092 | **4** |  | `sections/related_work.tex:361–361` | قيود السعة والسياق | 293 | The paired constraints are clearly signposted, though the first sentence contains several subordinate clauses. |
| 229 | P120 | **4** | v2 | `sections/methodology.tex:67–67` | بناء الوثائق وقائمة موضوعات التعليق | 293 | The mechanism progresses clearly, with some technical vocabulary and an English parenthetical to process. |
| 230 | P337 | **4** |  | `sections/conclusion.tex:70–70` | الآفاق المستقبلية للبحث | 293 | A clear problem statement is followed by a longer sentence listing several proposed steps and measures. |
| 231 | P031 | **4** |  | `sections/background.tex:11–11` | مفاهيم أساسية في الإخفاء اللغوي للمعلومات | 291 | The classification is structured, but the second sentence compresses mechanism and two limitations. |
| 232 | P301 | **4** |  | `sections/fresh_archive.tex:53–53` | أثر الإيجاز في جودة الكتابة | 288 | The comparison procedure is clear, though two parenthetical qualifications interrupt the second sentence. |
| 233 | P037 | **4** |  | `sections/background.tex:27–27` | نماذج اللغة الكبيرة بوصفها مولدات نصية | 285 | The contrast between token control and the proposed choices is clear, with a little technical terminology and an acronym. |
| 234 | P051 | **4** |  | `sections/related_work.tex:71–71` | حالة الأدبيات المنشورة | 277 | The chronological comparison is clear, although several dates and counts interrupt the opening sentence. |
| 235 | P132 | **4** |  | `sections/methodology.tex:132–132` | التضمين ثنائي الطبقة: اختيار موضع الرد وموضوع التعليق | 273 | The sequence is clear, but an English technical term and several indices interrupt the prose. |
| 236 | P224 | **4** |  | `sections/evaluation.tex:112–112` | تمييز التعليق المولد بين عشرة تعليقات (J1) | 260 | The procedure and interpretation follow a clear sequence, although the first sentence lists several actions and includes an English format name. |
| 237 | P339 | **4** |  | `sections/conclusion.tex:74–74` | الآفاق المستقبلية للبحث | 259 | The two sentences move clearly from possible changes to research actions, though both contain lists. |
| 238 | P256 | **4** | v2 | `sections/evaluation.tex:271–271` | اختبار التطوير بحمولات مستقلة باستخدام GPT-6 Luna | 258 | The stopping rule and outcome are clear, with several counts and qualifications to keep track of. |
| 239 | P170 | **4** |  | `sections/implementation.tex:15–15` | تدفق البيانات ومراحل التنفيذ | 255 | The ordered steps are clear, though the second sentence combines generation, testing, and two acceptance criteria. |
| 240 | P193 | **4** |  | `sections/receiver_operation.tex:21–21` | من السياق الظاهر إلى الرسالة المستخرجة | 249 | The chronological steps and failure condition are clear, despite several technical checks and an English acronym. |
| 241 | P040 | **4** |  | `sections/background.tex:36–36` | نماذج اللغة الكبيرة في الإخفاء اللغوي التوليدي | 241 | The definition is clear, but the example compresses encryption, keyword selection, generation, and rejection into one sentence. |
| 242 | P180 | **4** |  | `sections/implementation.tex:67–67` | إعداد النماذج وتحديد موضوع التعليق | 238 | The two sentences are direct, though the English parameter and numerical setting slightly interrupt the flow. |
| 243 | P060 | **4** |  | `sections/related_work.tex:117–117` | مجالات التطبيق | 232 | The item is coherent but combines English method names, a list of contextual cues and a qualified comparison. |
| 244 | P083 | **4** |  | `sections/related_work.tex:258–258` | مقاييس الأمان | 232 | The first sentence lists several related tests, while the second states the implication clearly. |
| 245 | P079 | **4** |  | `sections/related_work.tex:252–252` | مقاييس الأمان | 229 | The definition is clear, but the long second sentence adds a numerical condition and two limitations. |
| 246 | P010 | **4** |  | `sections/introduction.tex:12–12` | تمهيد | 216 | The roadmap is clear but packs four cross-references and several destinations into one sentence. |
| 247 | P024 | **4** |  | `sections/introduction.tex:67–67` | المساهمات الرئيسية | 204 | The contribution is explicit, though several qualifications and an English acronym interrupt the single sentence. |
| 248 | P016 | **4** |  | `sections/introduction.tex:34–34` | هدف البحث وحدوده | 202 | The objective is a single fairly long sentence combining design, implementation, comparison, and extraction testing. |
| 249 | P230 | **4** |  | `sections/evaluation.tex:137–137` | إسناد التعليق إلى محادثته الأصلية | 200 | Short sequential sentences explain the task and example, with only moderate numerical and acronym switching. |
| 250 | P202 | **4** | v2 | `sections/multicomment_example.tex:43–49` | من الاختيارات إلى النص ثم استخراج الرسالة بدقة | 193 | The example is easy to follow, although switching to an English quotation and back interrupts the Arabic flow. |
| 251 | P059 | **4** |  | `sections/related_work.tex:116–116` | مجالات التطبيق | 192 | The method is clear, though two English names and a sentence with several successive conditions slow the flow. |
| 252 | P116 | **4** |  | `sections/methodology.tex:51–51` | الفكرة العامة ومكونات النظام ومراحل العمل | 192 | One long causal sentence explains synchronization clearly but has several dependent clauses. |
| 253 | P183 | **4** | v2 | `sections/implementation.tex:73–73` | إعداد النماذج وتحديد موضوع التعليق | 188 | The contrast is concise, but numerical settings and the settings-hash detail require attention. |
| 254 | P025 | **4** |  | `sections/introduction.tex:68–68` | المساهمات الرئيسية | 172 | The compact contribution statement lists several coordination mechanisms in a dense sequence. |
| 255 | P139 | **4** |  | `sections/methodology.tex:168–168` | استخراج البتات لدى المستقبل | 169 | The concise process is understandable, though the parenthetical reference interrupts a dense sequence of operations. |
| 256 | P223 | **4** |  | `sections/evaluation.tex:108–108` | تقييم جودة التعليقات بنموذج لغة مستقل | 168 | Short sentences explain the contrast clearly, though the embedded English quotation interrupts the Arabic flow. |
| 257 | P219 | **4** |  | `sections/evaluation.tex:92–92` | تعريف المقاييس وطريقة حسابها | 148 | One compact explanation is readable, although the long final qualification and English metric name make it slightly heavy. |
| 258 | P140 | **4** |  | `sections/methodology.tex:169–169` | استخراج البتات لدى المستقبل | 146 | The step is clear, but the inline output format and final configuration qualifier interrupt the flow. |
| 259 | P106 | **4** |  | `sections/methodology.tex:37–37` | الفكرة العامة ومكونات النظام ومراحل العمل | 144 | The labeled item packs payload, models, style constraints and retry limits into one list. |
| 260 | P038 | **4** |  | `sections/background.tex:32–32` | نماذج اللغة الكبيرة في الإخفاء اللغوي التوليدي | 138 | Three English model names interrupt the Arabic sentence, although the transition to the classification is straightforward. |
| 261 | P287 | **4** | v2 | `sections/prompt_ablation.tex:38–38` | إجراء التقييم ونتائج المقارنة | 134 | The comparison is clear, although two condition labels and a numeric ratio interrupt the sentence. |
| 262 | P107 | **4** |  | `sections/methodology.tex:38–38` | الفكرة العامة ومكونات النظام ومراحل العمل | 129 | The item combines several publishing settings with a contrasting clause about reply position. |
| 263 | P234 | **4** | v2 | `sections/evaluation.tex:147–147` | ملاءمة أسلوب السياق | 128 | The comparison is understandable in one sentence, but scores and an English acronym interrupt the flow. |
| 264 | P076 | **4** | v2 | `sections/related_work.tex:217–217` | مقاييس السعة | 120 | Two clear examples, but numbers, system names, and a parenthetical bit string add visual switching. |
| 265 | P074 | **4** | v2 | `sections/related_work.tex:215–215` | مقاييس السعة | 72 | The concise example is clear, though several numbers and a parameter interrupt the Arabic flow. |
| 266 | P146 | **4** |  | `sections/methodology.tex:183–183` | تحضير الحمولة النصية وضغطها | 66 | The item is brief, but the specialized trie terminology and English named method are not explained here. |
| 267 | P070 | **4** |  | `sections/related_work.tex:179–183` | مقاييس السعة | 41 | The compact pair of formulas requires interpretation of mathematical symbols and an English acronym. |
| 268 | P003 | **3** |  | `sections/abstract.tex:32–32` | sections/abstract.tex | 354 | The aim, mechanism, and black-box assumption follow clearly, though the central sentence carries several clauses. |
| 269 | P001 | **3** |  | `sections/abstract.tex:28–28` | sections/abstract.tex | 339 | Clear progression from definition to model-access limitation, with one moderately long explanatory sentence. |
| 270 | P030 | **3** |  | `sections/background.tex:9–9` | مفاهيم أساسية في الإخفاء اللغوي للمعلومات | 319 | The definition, familiar example, and contrast with other media form a clear progression; one parenthesis adds minor interruption. |
| 271 | P055 | **3** |  | `sections/related_work.tex:110–110` | مجالات التطبيق | 269 | A focused definition and brief comparison flow naturally; the technical terms add only minor density. |
| 272 | P216 | **3** |  | `sections/evaluation.tex:81–81` | تعريف المقاييس وطريقة حسابها | 259 | Two direct sentences distinguish the denominators and explain the averaging order, though the second carries several steps. |
| 273 | P182 | **3** | v2 | `sections/implementation.tex:71–71` | إعداد النماذج وتحديد موضوع التعليق | 253 | The two-stage selection process and its purpose are clear; one technical variable adds minor friction. |
| 274 | P133 | **3** |  | `sections/methodology.tex:133–133` | التضمين ثنائي الطبقة: اختيار موضع الرد وموضوع التعليق | 234 | Two orderly sentences explain the choice; the second accumulates several context inputs. |
| 275 | P085 | **3** |  | `sections/related_work.tex:290–290` | توظيف مصادر المعرفة الخارجية | 230 | The purpose and three possible uses are clearly stated, with only a moderately long opening sentence. |
| 276 | P018 | **3** |  | `sections/introduction.tex:38–38` | هدف البحث وحدوده | 224 | The evaluation scope and limitations are stated directly, with modest cross-reference clutter. |
| 277 | P036 | **3** |  | `sections/background.tex:22–22` | مفاهيم أساسية في الإخفاء اللغوي للمعلومات | 222 | The contrast between capacity and contextual fit is explained in three reasonably direct sentences. |
| 278 | P034 | **3** |  | `sections/background.tex:18–18` | مفاهيم أساسية في الإخفاء اللغوي للمعلومات | 196 | The definition and detection consequence are direct; the English parenthetical causes a small interruption. |
| 279 | P167 | **3** |  | `sections/implementation.tex:12–12` | تدفق البيانات ومراحل التنفيذ | 184 | Two direct sentences describe the input and conditional page retrieval clearly. |
| 280 | P311 | **3** |  | `sections/conclusion.tex:6–6` | خلاصات البحث وآفاقه المستقبلية | 180 | The chapter roadmap is clear, though its three cross-referenced destinations lengthen the sentence. |
| 281 | P155 | **3** |  | `sections/multicomment.tex:33–33` | وظيفة حقول النقل وكلفتها | 172 | Two short sentences clearly distinguish transport fields from payload and explain how fields span comments. |
| 282 | P268 | **3** |  | `sections/datasets.tex:37–37` | الانتقال من جودة التعليق إلى استخراج الرسائل وإعادة البناء | 166 | A concise transition states the next objective clearly; the technical conditions slightly lengthen it. |
| 283 | P309 | **3** | v2 | `sections/research_answers.tex:18–18` | الإجابة عن أسئلة البحث | 164 | A focused conclusion with a clear qualification, though the final sentence is somewhat long. |
| 284 | P072 | **3** | v2 | `sections/related_work.tex:212–212` | مقاييس السعة | 159 | Clear comparison and progression; the phrase describing reported figures is slightly awkward. |
| 285 | P080 | **3** |  | `sections/related_work.tex:253–253` | مقاييس الأمان | 152 | A concise definition and explanation of class imbalance are connected clearly, with one English metric label. |
| 286 | P026 | **3** |  | `sections/introduction.tex:69–69` | المساهمات الرئيسية | 150 | A clear actor and concrete sequence make the mechanism readable despite the technical vocabulary. |
| 287 | P318 | **3** |  | `sections/conclusion.tex:26–26` | المساهمات العلمية وخلاصات البحث | 132 | The evaluation setup is clear, with mild numeric and acronym switching in one sentence. |
| 288 | P138 | **3** |  | `sections/methodology.tex:167–167` | استخراج البتات لدى المستقبل | 131 | A short procedural item is clear despite the long English model identifier. |
| 289 | P105 | **3** |  | `sections/methodology.tex:36–36` | الفكرة العامة ومكونات النظام ومراحل العمل | 130 | A clear labeled item lists several extraction and ordering settings in a compact sequence. |
| 290 | P209 | **3** |  | `sections/evaluation.tex:18–18` | التقييم التجريبي | 129 | One clear sentence introduces the table, though its final list of what the table covers is slightly packed. |
| 291 | P259 | **3** |  | `sections/evaluation.tex:284–284` | مناقشة صلاحية النتائج وقيود صحتها | 128 | A concise introductory sentence signals the scope and structure, though its abstract phrasing is slightly formal. |
| 292 | P057 | **3** |  | `sections/related_work.tex:114–114` | مجالات التطبيق | 125 | A concise list item explains the mechanism, with only a count and technical terminology adding slight weight. |
| 293 | P108 | **3** |  | `sections/methodology.tex:39–39` | الفكرة العامة ومكونات النظام ومراحل العمل | 123 | The labeled list is concise, with a modest concentration of technical operations. |
| 294 | P280 | **3** |  | `sections/prompt_ablation.tex:12–12` | العينة التشخيصية والأنماط السبعة للكتابة | 122 | The item is concise and clear, with only a short English label interrupting the Arabic. |
| 295 | P104 | **3** |  | `sections/methodology.tex:35–35` | الفكرة العامة ومكونات النظام ومراحل العمل | 121 | The labeled item is clear, though its compact list contains several document-processing rules. |
| 296 | P282 | **3** |  | `sections/prompt_ablation.tex:14–14` | العينة التشخيصية والأنماط السبعة للكتابة | 115 | The compact description uses a short inserted list of examples and an English label. |
| 297 | P073 | **3** | v2 | `sections/related_work.tex:214–214` | مقاييس السعة | 113 | A focused example with one numeric result; the closing comparison lengthens the sentence slightly. |
| 298 | P144 | **3** |  | `sections/methodology.tex:181–181` | تحضير الحمولة النصية وضغطها | 106 | A short, direct item; the English encoding label is the main reading interruption. |
| 299 | P145 | **3** |  | `sections/methodology.tex:182–182` | تحضير الحمولة النصية وضغطها | 102 | A concise account of the representation, with one English encoding label and compact technical wording. |
| 300 | P114 | **3** |  | `sections/methodology.tex:48–48` | الفكرة العامة ومكونات النظام ومراحل العمل | 86 | Three sequential actions are clear, though the anticipatory validation phrase adds technical density. |
| 301 | P115 | **3** |  | `sections/methodology.tex:49–49` | الفكرة العامة ومكونات النظام ومراحل العمل | 86 | A concise sequence combines rebuilding lists, extracting indices and converting them to bits. |
| 302 | P011 | **2** |  | `sections/introduction.tex:17–17` | دوافع ومبررات البحث | 131 | A short, direct sentence introduces the two motivations clearly. |
| 303 | P077 | **2** | v2 | `sections/related_work.tex:220–220` | مقاييس السعة | 125 | A concise, direct conclusion that states the comparison limitation clearly. |
| 304 | P304 | **2** |  | `sections/research_answers.tex:4–4` | الإجابة عن أسئلة البحث | 125 | A concise introductory sentence clearly states the purpose and links to the research questions. |
| 305 | P081 | **2** |  | `sections/related_work.tex:254–254` | مقاييس الأمان | 120 | A direct definition uses a short, concrete list of text modifications. |
| 306 | P058 | **2** |  | `sections/related_work.tex:115–115` | مجالات التطبيق | 117 | A short, direct description follows a clear label and count. |
| 307 | P089 | **2** |  | `sections/related_work.tex:349–349` | القيود والمفاضلات في الأدبيات | 113 | A concise introductory sentence clearly signals the six categories that follow. |
| 308 | P188 | **2** |  | `sections/receiver_operation.tex:10–10` | المشاهدات العامة والإعداد المشترك والبيانات الخاصة | 105 | A concise list item identifies the public observations in straightforward Arabic. |
| 309 | P283 | **2** |  | `sections/prompt_ablation.tex:15–15` | العينة التشخيصية والأنماط السبعة للكتابة | 104 | The concise item clearly describes how the topic guides the conversational response. |
| 310 | P131 | **2** |  | `sections/methodology.tex:130–130` | التضمين ثنائي الطبقة: اختيار موضع الرد وموضوع التعليق | 102 | A concise sentence introduces the two decisions with a clear actor and purpose. |
| 311 | P109 | **2** |  | `sections/methodology.tex:42–42` | الفكرة العامة ومكونات النظام ومراحل العمل | 101 | A brief sentence clearly introduces the subsequent sequence of stages. |
| 312 | P204 | **2** | v2 | `sections/multicomment_example.tex:53–53` | من الاختيارات إلى النص ثم استخراج الرسالة بدقة | 101 | A short and direct statement of the example?s implication. |
| 313 | P019 | **2** |  | `sections/introduction.tex:50–50` | أسئلة البحث | 100 | A short and straightforward introduction to the research questions. |
| 314 | P082 | **2** |  | `sections/related_work.tex:255–255` | مقاييس الأمان | 96 | A short definition clearly identifies the texts and the classification error. |
| 315 | P103 | **2** |  | `sections/methodology.tex:34–34` | الفكرة العامة ومكونات النظام ومراحل العمل | 94 | A concise labeled list item identifies the conversation settings directly. |
| 316 | P279 | **2** |  | `sections/prompt_ablation.tex:10–10` | العينة التشخيصية والأنماط السبعة للكتابة | 89 | A short, direct sentence introduces the two experimental factors and their purpose. |
| 317 | P331 | **2** |  | `sections/conclusion.tex:55–55` | حدود البحث وقيود صلاحية النتائج | 89 | A brief, clear introduction frames the scope of the limitations. |
| 318 | P286 | **2** | v2 | `sections/prompt_ablation.tex:36–36` | إجراء التقييم ونتائج المقارنة | 83 | A concise introductory sentence clearly signals the observations that follow. |
| 319 | P297 | **2** |  | `sections/fresh_archive.tex:20–20` | مقارنة نمطي الكتابة وسياسات اختيار الرد | 78 | A short, direct item states the attempt limit and its role. |
| 320 | P066 | **2** |  | `sections/related_work.tex:163–163` | مقاييس السعة | 77 | A short, focused introduction states the purpose of the measures directly. |
| 321 | P281 | **2** |  | `sections/prompt_ablation.tex:13–13` | العينة التشخيصية والأنماط السبعة للكتابة | 77 | A brief, direct description explains the combination of writing instructions and a target topic. |
| 322 | P111 | **2** |  | `sections/methodology.tex:45–45` | الفكرة العامة ومكونات النظام ومراحل العمل | 76 | Three related actions form a short and straightforward sequence. |
| 323 | P102 | **2** |  | `sections/methodology.tex:32–32` | الفكرة العامة ومكونات النظام ومراحل العمل | 73 | A short sentence clearly introduces the six parameter groups. |
| 324 | P312 | **2** |  | `sections/conclusion.tex:12–12` | المساهمات العلمية وخلاصات البحث | 71 | A short, focused contribution label with straightforward academic phrasing. |
| 325 | P328 | **2** |  | `sections/conclusion.tex:45–45` | المساهمات العلمية وخلاصات البحث | 71 | A concise label states the archive reconstruction and policy comparison contribution. |
| 326 | P322 | **2** |  | `sections/conclusion.tex:34–34` | المساهمات العلمية وخلاصات البحث | 70 | A short, focused label frames the capacity and complete-message extraction gap. |
| 327 | P187 | **2** |  | `sections/receiver_operation.tex:8–8` | المشاهدات العامة والإعداد المشترك والبيانات الخاصة | 69 | A short, direct sentence introduces the three data categories. |
| 328 | P113 | **2** |  | `sections/methodology.tex:47–47` | الفكرة العامة ومكونات النظام ومراحل العمل | 68 | The two sequential actions are concise and easy to follow. |
| 329 | P317 | **2** |  | `sections/conclusion.tex:22–22` | المساهمات العلمية وخلاصات البحث | 65 | A concise contribution label identifies the evaluation factors and outcomes. |
| 330 | P338 | **2** |  | `sections/conclusion.tex:72–72` | الآفاق المستقبلية للبحث | 61 | A concise label identifies changes to live conversations and web sources. |
| 331 | P078 | **2** |  | `sections/related_work.tex:250–250` | مقاييس الأمان | 58 | A concise sentence introduces the four measures directly. |
| 332 | P336 | **2** |  | `sections/conclusion.tex:68–68` | الآفاق المستقبلية للبحث | 55 | A concise, focused future-work label with clear terminology. |
| 333 | P056 | **2** |  | `sections/related_work.tex:112–112` | مجالات التطبيق | 54 | A short, direct sentence introduces the list clearly. |
| 334 | P342 | **2** |  | `sections/conclusion.tex:80–80` | الآفاق المستقبلية للبحث | 54 | A concise label states the multi-post and sender-behavior research direction. |
| 335 | P314 | **2** |  | `sections/conclusion.tex:16–16` | المساهمات العلمية وخلاصات البحث | 53 | A concise contribution label states the design and black-box setting clearly. |
| 336 | P340 | **2** |  | `sections/conclusion.tex:76–76` | الآفاق المستقبلية للبحث | 45 | A short, direct label names the intended evaluation extensions. |
| 337 | P068 | **2** |  | `sections/related_work.tex:170–173` | مقاييس السعة | 42 | A simple labeled formula communicates a single ratio with little surrounding prose. |
| 338 | P067 | **2** |  | `sections/related_work.tex:166–169` | مقاييس السعة | 40 | A simple labeled formula communicates a single ratio with little surrounding prose. |
| 339 | P335 | **1** |  | `sections/conclusion.tex:65–65` | الآفاق المستقبلية للبحث | 70 | A short, direct sentence introduces the future research directions. |
| 340 | P214 | **1** |  | `sections/evaluation.tex:73–73` | تعريف المقاييس وطريقة حسابها | 66 | A short, direct sentence introduces the metric definitions. |
| 341 | P112 | **1** |  | `sections/methodology.tex:46–46` | الفكرة العامة ومكونات النظام ومراحل العمل | 60 | A concise sentence states a single transformation clearly. |
| 342 | P110 | **1** |  | `sections/methodology.tex:44–44` | الفكرة العامة ومكونات النظام ومراحل العمل | 56 | A short, direct action describes one stage with no visual clutter. |
| 343 | P023 | **1** |  | `sections/introduction.tex:65–65` | المساهمات الرئيسية | 50 | A concise and direct introduction to the contributions. |
| 344 | P250 | **1** |  | `sections/evaluation.tex:251–251` | استخراج مقتطفات المصادر باستخدام Qwen 3.5 9B | 42 | A short, direct transition clearly introduces the two diagnostic checks. |
