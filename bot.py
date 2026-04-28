import telebot
import schedule
import time
import google.generativeai as genai
import feedparser
from datetime import datetime

# ===== الإعدادات =====
BOT_TOKEN = "8735823778:AAG7AFOzFYAv3-Nbma9AZeaDFzU1VC5zeIQ"
CHANNEL_ID = "t.me/DIGIITLY"
GEMINI_API_KEY = AIzaSyB_yO0B_BLwfC2-3hqHeVb1REuxCPSse14"

# ===== مصادر RSS التقنية العربية =====
RSS_FEEDS = [
    "https://feeds.feedburner.com/arabnet",
    "https://www.tech-wd.com/wd/feed/",
    "https://aitnews.com/feed/",
    "https://www.masrawy.com/tech/rss",
]

# ===== إعداد Gemini =====
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# ===== إعداد البوت =====
bot = telebot.TeleBot(BOT_TOKEN)

# تتبع الأخبار المنشورة لتجنب التكرار
published_urls = set()

# ===== جلب الأخبار من RSS =====
def get_tech_news():
    articles = []
    for feed_url in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_url)
            for entry in feed.entries[:2]:  # أخذ أحدث خبرين من كل مصدر
                if entry.link not in published_urls:
                    articles.append({
                        "title": entry.title,
                        "desc": entry.get("summary", entry.title),
                        "url": entry.link
                    })
        except Exception as e:
            print(f"❌ خطأ في RSS: {feed_url} - {e}")
    return articles[:3]  # أحدث 3 أخبار فقط

# ===== توليد المنشور بالذكاء الاصطناعي =====
def generate_post(title, desc):
    prompt = f"""
أنت محرر قناة تقنية عربية محترفة.
اكتب منشوراً جذاباً بالعربية عن هذا الخبر:

العنوان: {title}
التفاصيل: {desc}

الشروط:
- ابدأ بإيموجي مناسب
- اكتب بأسلوب بسيط وشيق
- أضف تحليلاً قصيراً
- أضف هاشتاقات في النهاية
- لا تتجاوز 200 كلمة
"""
    response = model.generate_content(prompt)
    return response.text

# ===== نشر الأخبار =====
def post_news():
    print(f"⏰ جاري النشر... {datetime.now()}")
    articles = get_tech_news()

    if not articles:
        print("❌ لا توجد أخبار جديدة")
        return

    for article in articles:
        post = generate_post(article["title"], article["desc"])

        try:
            bot.send_message(CHANNEL_ID, post)
            published_urls.add(article["url"])  # تسجيل الخبر كمنشور
            print(f"✅ تم نشر: {article['title'][:50]}")
            time.sleep(30)  # انتظار 30 ثانية بين المنشورات
        except Exception as e:
            print(f"❌ خطأ في النشر: {e}")

# ===== الجدول الزمني =====
schedule.every().day.at("09:00").do(post_news)
schedule.every().day.at("15:00").do(post_news)
schedule.every().day.at("21:00").do(post_news)

print("🤖 البوت يعمل...")
post_news()  # نشر فوري عند التشغيل

while True:
    schedule.run_pending()
    time.sleep(60)
