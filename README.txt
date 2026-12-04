UGLY DEVIL — ڕێنماییا بڵاوکرنێ

ئەم پەڕگەیە بۆ بڵاوکرنا ماڵپەڕێ Flask ئامادەیە.
پێکهاتە: app.py، requirements.txt، و .python-version

هەنگاوێن بڵاوکرن ل Render:
1. پڕۆژەکە بار بکە بۆ GitHub repository.
2. ل Render، New > Web Service هەلبژێرە و repository ـێ خۆ پەیوەست بکە.
3. Build Command: pip install -r requirements.txt
4. Start Command: gunicorn app:app
5. کە بڵاو بوو، Render URL ـەکا گشتی ددەت.

گرنگ:
- URL ـا Render بۆ تاقیکرن و دیمۆ بەکاربهێنە؛ free instance بۆ بەرھەمێ فەرمی و هەمیشە بەردەست نینە و دکاریت خەو بکەت.
- بۆ ماڵپەڕێ هەمیشە بەردەست، پلانا پارەدانا میوانداری هەلبژێرە.
- Domain ـێ وەک uglydevil.com جودایە و تەنێ کە domain ـەکە بکڕی و پەیوەندی بکەی دێ کار بکەت.
- خاڵێن یارییان ل وێبگەڕێ بە شێوەی local هەڵدگیرێن؛ هەر بەکارهێنەر ل ئامێرێ خۆدا خاڵێن خۆی دبینیت.
- یاریگەهەکە تەنێ خاڵێن مەجاز بەکارئینیت و پارەدان ناگرێت.

لە کۆمپیوتەرێ خۆدا بۆ کارپێکرن:
python app.py
