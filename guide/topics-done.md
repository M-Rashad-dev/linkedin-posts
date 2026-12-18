# مواضيع اتنشرت قبل كده — متتكررش

## بوستات محمد القديمة (قبل الأتمتة)
- Form Request Validation في Laravel (كونترولر زحمة → Validation في مكانها)
- Polymorphic Relations / Morph (Comments على Posts وVideos)
- Database Indexing في Laravel (الموقع بطيء رغم إن الـ Queries شغالة)
- N+1 / الـ Queries جوه Loop و withCount
- Race Condition (حساب بنكي وخصمين في نفس الوقت)
- مشاكل الـ Concurrency: Dirty Read، Lost Update، Non-Repeatable Read، Phantom Read
- Transaction Isolation Levels (Read Uncommitted → Serializable)
- أنهي Isolation Level تستخدم
- Pessimistic vs Optimistic Locking
- System Design: نظام حجز تذاكر/إيفنتات (Booking Service, Message Queue, Payment)

## بوستات الأتمتة
| # | التاريخ | الموضوع |
|---|---|---|
| 1 | 2026-12-10 (نزل تجربة 4:28 العصر) | Memory exhausted: chunkById و lazyById |
| 2 | 2026-12-11 pm | env() بترجع null بعد config:cache (بدل بوست تحديث PHP اللي اتشال) |
| 3 | 2026-12-12 am | إزاي تقرا رسالة الخطأ |
| 4 | 2026-12-12 pm | React: مش كل حاجة محتاجة useEffect |
| 5 | 2026-12-13 am | مشاريع البورتفوليو للجونيور |
| 6 | 2026-12-13 pm | Laravel 13: Queue::route و Attributes و Cache::touch |
| 7 | 2026-12-14 am | 4 عادات في Git |
| 8 | 2026-12-14 pm | نقاش: الـ AI هياخد شغل المبرمجين؟ |
| 9 | 2026-12-15 am | SQL Injection مع whereRaw |
| 10 | 2026-12-15 pm | React 19.3: ViewTransition |
| 11 | 2026-12-16 am | الخروج من Tutorial Hell |
| 12 | 2026-12-16 pm | إرسال الإيميل في Queue: ShouldQueue |
| 13 | 2026-12-17 am | Rate Limiting للـ Login والـ OTP |
| 14 | 2026-12-17 pm | نقاش: Monolith ولا Microservices |
| 15 | 2026-12-11 (بدري، ~1 الضهر) | خبر: Laravel Rust و Laravel Go |
| 16 | 2026-12-11 pm | أسيب PHP وأروح لـ Laravel Rust؟ الأرقام والتمن |
| 17 | 2026-12-13 am | خبر: Packagist بيجيب الـ Advisories من GitHub مباشرة (composer update بيفشل، composer audit) |
| 18 | 2026-12-12 pm | خبر: GPT-6.3 Astra من OpenAI (Persistent Mode، صوت وفيديو، الأرقام من OpenAI) — بطلب محمد |
| 19 | 2026-12-13 pm | خبر: قاعدة dimensions بقت بترفض SVG (Stored XSS، image:allow_svg) — Laravel News 10 ديسمبر |
| 20 | 2026-12-20 am | APP_DEBUG=true في Production |
| 21 | 2026-12-20 pm | الـ Job بتشتغل قبل الـ Commit: afterCommit و after_commit |
| 22 | 2026-12-21 am | إزاي تسأل سؤال تقني صح |
| 23 | 2026-12-21 pm | Mass Assignment: $request->all() و $fillable و validated() |
| 24 | 2026-12-22 am | الفلوس متتخزنش float: decimal أو Integer بالقروش |
| 25 | 2026-12-22 pm | React: key={index} بيلخبط اللستة |
| 26 | 2026-12-23 am | التوقيت: خزّن UTC واعرض بتوقيت العيادة/المستخدم |
| 27 | 2026-12-23 pm | IDOR و Policies و Gate::authorize |
| 28 | 2026-12-24 am | React: الـ State زي Snapshot و setCount(c => c + 1) |
| 29 | 2026-12-24 pm | الـ Scheduler على أكتر من سيرفر: onOneServer و withoutOverlapping |
| 30 | 2026-12-25 am | Http Client: timeout و connectTimeout و retry |
| 31 | 2026-12-25 pm | نقاش: Inertia ولا API منفصل مع React |
| 32 | 2026-12-26 am | نقاش: بتكتب Tests؟ |
| 33 | 2026-12-26 pm | cursorPaginate بدل paginate (OFFSET) في الجداول الكبيرة |
| 34 | 2026-12-18 pm | دعم PHP 8.2 بيخلص 31 ديسمبر 2026: أحدّث لأنهي نسخة؟ (بطلب محمد، بأسلوب #16) |
| 35 | 2026-12-14 pm | خبر: ثغرة Vite Dev Server CVE-2026-140097 بتتستغل (Unit 42 يوم 10 ديسمبر، CISA KEV يوم 11 ديسمبر) |
| 36 | 2026-12-18 am | خبر: تحديث PHP الأمني 17 ديسمبر (8.2.37 / 8.3.38 / 8.4.29 / 8.5.14 / 8.6.1، 15 CVE منهم 5 Critical) |
| 37 | 2026-12-28 pm | الـ Queue Worker شغال بالكود القديم: queue:restart بعد الـ Deploy |
| 38 | 2026-12-29 am | الصور 404 على السيرفر: storage:link و Storage::url |
| 39 | 2026-12-29 pm | React: Race Condition في الـ Fetch جوه useEffect (ignore و Cleanup) |
| 40 | 2026-12-30 am | Enum Casting لحالات الأوردر بدل النصوص |
| 41 | 2026-12-30 pm | الكاش بيعرض سعر قديم: Cache::remember و Cache::forget |
| 42 | 2026-12-31 am | أول أسبوع في مشروع كبير: إزاي تقرا الكود |
| 43 | 2026-12-31 pm | MySQL: utf8 (utf8mb3) و utf8mb4 والإيموجي (Error 1366) |
| 44 | 2027-01-01 am | SoftDeletes وقاعدة unique: withoutTrashed والـ Unique Index |
| 45 | 2027-01-01 pm | نقاش: Repository Pattern في Laravel |
| 46 | 2027-01-02 am | Git: revert مش reset --force على Branch مشترك |
| 47 | 2027-01-02 pm | API Resources: متعملش return للموديل مباشرة |
| 48 | 2027-01-03 am | laravel.log ملّى الهارد: daily و LOG_DAILY_DAYS و LOG_LEVEL |
| 49 | 2027-01-03 pm | نقاش: أول شغلانة Freelance ولا شركة |
| 50 | 2027-01-04 am | React: تقسيم Component كبير (600 سطر) و Custom Hook |
| 51 | 2026-12-19 am | خبر: Gemini Helium من جوجل (18 ديسمبر، بديل Gemini 4 Hydrogen، $1.50/$7.50، Tokens أقل) — بطلب محمد |

ملحوظة: بوست #2 (env و config:cache) اتنقل لـ 2026-12-18 am عشان خبر Laravel Rust/Go.
ملحوظة: بوست #4 (React useEffect) اتنقل لـ 2026-12-18 pm عشان خبر Packagist/Composer.
ملحوظة: بوست #6 (Laravel 13 features) اتنقل لـ 2026-12-19 pm عشان خبر SVG (#19) ياخد 13 pm. اتحط في pm مش am عشان خبر Packagist (#17) في 13 am ميتأجلش ويبقى قديم.
ملحوظة: بوست #4 (React useEffect) اتنقل لـ 2026-12-27 am عشان بوست PHP 8.2 (#34) ياخد 18 pm، بطلب محمد.
ملحوظة: بوست #17 (Packagist) اتنقل لـ 2026-12-13 am عشان خبر GPT-6.3 Astra ياخد 12 pm، وبوست #5 (البورتفوليو) اتنقل لـ 2026-12-19 am.
ملحوظة: بوست #8 (نقاش الـ AI) اتنقل لـ 2026-12-27 pm عشان خبر ثغرة Vite (#35) ياخد 14 pm.
ملحوظة: بوست #2 (env و config:cache) اتنقل تاني لـ 2026-12-28 am عشان خبر تحديث PHP الأمني (#36) ياخد 18 am.
ملحوظة: بوست #5 (البورتفوليو) اتنقل لـ 2027-01-04 pm عشان خبر Gemini Helium (#51) ياخد 19 am.

## أخبار اتشافت ومتكتبش عنها (عشان متتكررش)
- 2026-12-11: Node.js security release يوم 9 ديسمبر (22.24.0 / 24.24.0 / 26.15.0، 17 CVE، 4 High). اتشاف ومتكتبش لأن أغلب المشاريع مش متأثرة.
- 2026-12-11: Laravel security advisories (اتصلحت في 12.75.0 / 13.45.0 يوم 1 ديسمبر) قديمة أكتر من أسبوع، اتذكرت بس جوه بوست #17.
- 2026-12-12: PHP2Shell (CVE-2026-109618/109619) ثغرات PHP من 21 أكتوبر، وتحديثات PHP يوم 19 نوفمبر (8.5.13 / 8.4.28 / 8.6.0): قديمة، متكتبش.
- 2026-12-12: React RSC CVE-2026-126187 (أكتوبر/نوفمبر) و React Router CVE-2026-139995 (18 نوفمبر): قديمة، متكتبش.
- 2026-12-12: Laravel 13.46 (9 ديسمبر: Worker::reportUsing و DB::usingReadPdo و Process::inheritStdio): إصدار أسبوعي عادي، اتشاف ومتكتبش لوحده.
- 2026-12-12: هجوم PostHog (6-8 ديسمبر، مفاتيح AI في الـ Traces) و GitHub تقرير حادثة مايو: بعيد عن مجال محمد، متكتبش.
- 2026-12-13: ثغرة phpAfterShell (CVE-2026-126714، اتصلحت 19 نوفمبر) و Laravel 22 CVE (اتنشرت 2-4 ديسمبر، الحل في 12.74.0 / 13.44.1) و React CVE-2026-130165 (23 نوفمبر): قديمة، متكتبش.
- 2026-12-13: Laravel 12.76 / 12.77 (8 و10 ديسمبر): إصدارات أسبوعية عادية، متكتبش.
- 2026-12-15: Laravel MCP 1.4.0 (اتطلق 10 ديسمبر، مقال Laravel News يوم 14: Skill::make و Response::embeddedResource): إصدار package صغير، متكتبش. Laravel 12.77.0 (10 ديسمبر): إصدار عادي. مفيش إصدار PHP أو React أو أمني جديد بين 12 و15 ديسمبر (php.net و react.dev). DeepSeek V4.1-Flash-1214 و OpenAI Skydive (تحكم في الماك) و Gemini Agent (14 ديسمبر): مش أخبار مطورين كبيرة كفاية، متكتبش.
- 2026-12-16/17: Laravel 13.47 (16 ديسمبر، Batched Job Assertions): إصدار أسبوعي عادي. Laravel Rust/Go v0.4 (16 ديسمبر، Unique Jobs و Precognition): إصدار Beta صغير بعد بوستين عن نفس الموضوع، متكتبش. State of PHP 2026 (Laravel News 15 ديسمبر): متكتبش. ثغرة mysql2 لـ Node (CVE-2026-139877، 30 نوفمبر): قديمة. OpenAI Skydive و Gemini Agent: اتشافوا قبل كده.
- 2026-12-17 (تشغيل بالليل): Next.js December 2026 security release (15 ديسمبر، 16.5.2 / 15.5.31، أغلبها DoS ومفيش استغلال): محمد مش بيستخدم Next.js، متكتبش. ثغرة MariaDB في RPAD() (اتنشرت 16 ديسمبر، 9.9، محتاجة يوزر داتابيز، الحل نازل من 16 نوفمبر في 10.11.20 / 11.4.14 / 11.8.10، مفيش CVE ولا استغلال، المصدر الوحيد ملخص hol.org): متكتبش. Gemini Titanium (موديل أمني مقفول) و Replit/Cline (مش متأكد منه) و Laravel 13.47: متكتبش.
