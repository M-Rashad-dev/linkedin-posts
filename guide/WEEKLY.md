# المهمة الأسبوعية: تجهيز بوستات الأسبوع الجاي

بتشتغل كل أربع. بتجهز 14 بوست، اتنين كل يوم 8 الصبح (am) و6 بالليل (pm) بتوقيت القاهرة، من الجمعة الجاية لحد الخميس اللي بعدها.

1. اقرا guide/STYLE.md ثم guide/feedback.md ثم guide/topics-done.md.
2. اتعلم من تعديلات محمد: `git log --since="8 days ago" --stat` على posts/ و guide/. أي commit مش منك (author مش Claude) فيه تعديل على بوست = درس. افتح الـ diff، واكتب الدرس سطر في feedback.md بتاريخ النهارده.
3. دوّر على النت على أخبار الأسبوع: إصدارات Laravel وReact وPHP وNode، وثغرات أمنية مهمة. اختار خبر أو اتنين حقيقيين بمصادر.
4. اكتب 14 ملف posts/N.json (N بيكمل من آخر رقم). نفس شكل الملفات الموجودة: n, date, slot, slug, category, file, title, sub, og_title, og_desc, visual, text.
5. شغّل `python3 tools/gen_site.py` وبعدين بص على الصور (contact sheet) وصلّح أي حاجة طالعة برة النافذة أو مقلوبة.
6. حدّث جدول topics-done.md.
7. اعمل commit وpush على main.
8. ابعت إشعار لمحمد إن بوستات الأسبوع جاهزة، مع لينك https://m-rashad-dev.github.io/linkedin-posts/ ولو عاوز يعدل حاجة يقولك أو يعدلها في GitHub قبل معاد نشرها.

الملف queue.json هو اللي Zapier بيقرا منه كل يوم الساعة 8 و6. متغيرش شكله.
لو بوست اتنشر بدري بإيد أو تجربة، حط فيه "posted_at" (وقت النشر)، فبيتشال من الطابور ويظهر "نزل" في الصفحة.
