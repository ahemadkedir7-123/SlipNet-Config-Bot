import os, io, html, base64, logging
from flask import Flask, request, abort
import telebot
from telebot import types

TOKEN = os.environ["BOT_TOKEN"]
WEBHOOK_URL = os.environ["WEBHOOK_URL"].rstrip("/")
SECRET = os.environ["WEBHOOK_SECRET"]
CHANNELS = [
    ("@freeinternat10", "https://t.me/freeinternat10"),
    ("@Nur_Tunnel_free_ethiopian",
     "https://t.me/Nur_Tunnel_free_ethiopian")
]
logging.basicConfig(level=logging.INFO)
bot = telebot.TeleBot(TOKEN, parse_mode="HTML", threaded=False)
app = Flask(__name__)
sessions = {}

def esc(v):
    return html.escape(str(v or ""), quote=True)

def member(uid):
    for channel, url in CHANNELS:
        try:
            status = bot.get_chat_member(channel, uid).status
            if status not in ("creator", "administrator", "member"):
                return False
        except Exception as e:
            logging.warning("Membership check failed for %s: %s", channel, e)
            return False
    return True

def join_kb():
    k = types.InlineKeyboardMarkup()
    for i, (channel, url) in enumerate(CHANNELS, 1):
        k.add(types.InlineKeyboardButton(
            f"📢 Join Channel {i}", url=url
        ))
    k.add(types.InlineKeyboardButton(
        "✅ Verify Membership", callback_data="verify"
    ))
    return k

def menu():
    k = types.ReplyKeyboardMarkup(resize_keyboard=True)
    k.row("➕ Create SlipNet HTML")
    k.row("📢 Join Channel", "ℹ️ Help")
    return k

def allowed(m):
    if member(m.from_user.id):
        return True
    bot.send_message(m.chat.id, "Bot-ውን ለመጠቀም መጀመሪያ Channel-አችንን ይቀላቀሉ።", reply_markup=join_kb())
    return False

def html_page(d):
    title, desc = esc(d["title"]), esc(d["desc"])
    creator, tg, uri = esc(d["creator"]), esc(d["tg"]), esc(d["uri"])
    photo = d.get("photo") or ("data:image/svg+xml;charset=utf-8," +
        "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 120'%3E%3Ccircle cx='60' cy='60' r='55' fill='%230c2631'/%3E%3Ctext x='60' y='80' text-anchor='middle' font-size='65' fill='%2300f5c4'%3ES%3C/text%3E%3C/svg%3E")
    tg_html = f'<a class="tg" href="{tg}" target="_blank" rel="noopener">Telegram: {tg}</a>' if tg else ""
    return f'''<!doctype html><html lang="am"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#050d18"><title>{title}</title>
<style>
:root{{--a:#00f5c4;--b:#438cff;--c:#c34dff}}*{{box-sizing:border-box}}body{{margin:0;min-height:100vh;padding:24px 14px;background:radial-gradient(ellipse at 15% 5%,#12454b,transparent 45%),radial-gradient(ellipse at 95% 20%,#32164c,transparent 43%),#050d18;color:#efffff;font-family:system-ui,Arial,sans-serif}}
.orb{{position:fixed;width:180px;height:180px;border:1px solid #00f5c455;border-radius:50%;animation:float 9s ease-in-out infinite;pointer-events:none}}.o1{{top:8%;left:-100px}}.o2{{right:-110px;bottom:12%;animation-delay:-4s;border-color:#bd55ff66}}@keyframes float{{50%{{transform:translate(25px,-35px) scale(1.12)}}}}
.card{{position:relative;max-width:590px;margin:15px auto;padding:30px 22px;background:linear-gradient(145deg,#0c2028ed,#09151fee);border:1px solid #1b716c;border-radius:28px;text-align:center;box-shadow:0 0 35px #00eac42a}}
.avatar-ring{{width:132px;height:132px;margin:4px auto 18px;padding:5px;border-radius:50%;background:conic-gradient(var(--a),var(--b),var(--c),var(--a));animation:spin 5s linear infinite;box-shadow:0 0 25px #00f5c477}}.avatar{{width:100%;height:100%;border-radius:50%;object-fit:cover;border:4px solid #08151e;animation:counter 5s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}@keyframes counter{{to{{transform:rotate(-360deg)}}}}
h1{{font-size:clamp(23px,5vw,29px);background:linear-gradient(90deg,var(--a),white,var(--c));background-clip:text;color:transparent}}.desc{{color:#b6ced4;line-height:1.65}}.down{{font-size:42px;color:var(--a);animation:bob 1.6s ease-in-out infinite}}@keyframes bob{{50%{{transform:translateY(9px)}}}}
.import{{display:block;padding:21px 12px;border-radius:17px;text-decoration:none;color:#03131a;font-size:21px;font-weight:950;background:linear-gradient(105deg,#00e9ae,#00baff,#b64cff,#00e9ae);background-size:250% 100%;animation:flow 5s linear infinite;box-shadow:0 0 20px #00eac466}}@keyframes flow{{to{{background-position:250% 0}}}}
.steps{{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;margin:22px 0}}.step{{background:#102b34;border:1px solid #24515a;border-radius:14px;padding:13px 5px;color:#b9d0d7;font-size:13px}}.step b{{display:block;color:var(--a);font-size:22px}}
.guide{{margin:22px 0;padding:18px 15px;text-align:left;border:1px solid #24515a;border-radius:18px;background:#102630dd}}.guide h2{{text-align:center;color:var(--a);font-size:19px}}.guide p{{color:#b9d0d7;font-size:13px;line-height:1.6}}.tip{{padding:12px;border-left:3px solid var(--a);background:#00eac410;color:#a9c5ce;font-size:12px;line-height:1.6}}
.profile{{margin:24px 0 8px;color:#91b6c0;font-size:11px;letter-spacing:3px;font-weight:800}}.creator{{display:inline-block;padding:10px 22px;border:1px solid #00f5c477;border-radius:999px;color:#00f5c4;font-size:23px;font-weight:950;background:#00f5c416}}.tg{{display:block;color:var(--a);font-weight:800;overflow-wrap:anywhere;margin:14px 0}}.credit{{border-top:1px solid #24515a;margin-top:22px;padding-top:17px;color:#9fb8c0;font-size:13px}}.channel{{display:inline-block;margin-top:12px;padding:11px 18px;border:1px solid #00f5c4;border-radius:12px;color:#00f5c4;text-decoration:none;font-weight:800}}.note{{font-size:12px;color:#829ca6;line-height:1.55}}
</style></head><body><div class="orb o1"></div><div class="orb o2"></div><main class="card">
<div class="avatar-ring"><img class="avatar" src="{photo}" alt="Creator profile"></div><h1>{title} ✦</h1><p class="desc">{desc}</p><div class="down">↓</div>
<a class="import" href="{uri}">⚡ IMPORT TO SLIPNET</a>
<div class="steps"><div class="step"><b>01</b>Open config</div><div class="step"><b>02</b>Import to SlipNet</div><div class="step"><b>03</b>Connect</div></div>
<section class="guide"><h2>📘 Import እንዴት ይደረጋል?</h2>
<p><b>1.</b> “IMPORT TO SLIPNET” ይጫኑ።<br><b>2.</b> Android ከጠየቀ SlipNet ይምረጡ።<br><b>3.</b> በApp-ው ውስጥ Import ያረጋግጡ።<br><b>4.</b> አጠቃቀሙ የተፈቀደልዎ ከሆነ Connect ይጫኑ።</p>
<div class="tip"><b>SlipNet ካልከፈተ?</b><br>App-ው መጫኑን ያረጋግጡ። HTML-ውን Chrome ውስጥ ይክፈቱ። Android ወይም App ስሪቱ URI-ውን ላይደግፍ ይችላል።</div></section>
<div class="profile">✦ CREATOR INFORMATION ✦</div><div class="creator">{creator}</div>{tg_html}
<div class="credit">SLIPNET CONFIG · ፈጣሪ፦ {creator}</div><a class="channel" href="{esc(CHANNEL_URL)}" target="_blank" rel="noopener">📢 Join None_Breaker Channel</a>
<p class="note">Share configs only with people you authorize. The import link may provide access to a service.</p></main></body></html>'''

def finish(m, d):
    try:
        content = html_page(d).encode("utf-8")
        filename = "".join(c if c.isalnum() or c in "-_" else "-" for c in d["title"])[:40] or "SlipNet-Config"
        f = io.BytesIO(content); f.name = filename + ".html"
        bot.send_document(m.chat.id, f, caption="✅ HTML ፋይልዎ ተዘጋጅቷል። Chrome ውስጥ ይክፈቱት።")
        bot.send_message(m.chat.id, "ሌላ Config ለመፍጠር ቁልፉን ይጫኑ።", reply_markup=menu())
    except Exception:
        logging.exception("Failed to generate HTML")
        bot.send_message(m.chat.id, "HTML ማዘጋጀት አልተቻለም።")
    finally:
        sessions.pop(m.from_user.id, None)

@bot.message_handler(commands=["start"])
def start(m):
    if allowed(m):
        bot.send_message(m.chat.id, "👋 <b>SlipNet Config Studio</b>\nየራስዎን HTML ፋይል ይፍጠሩ።", reply_markup=menu())

@bot.message_handler(commands=["cancel"])
def cancel(m):
    sessions.pop(m.from_user.id, None)
    bot.send_message(m.chat.id, "ሂደቱ ተሰርዟል።", reply_markup=menu())

@bot.callback_query_handler(func=lambda c: c.data == "verify")
def verify(c):
    if member(c.from_user.id):
        bot.answer_callback_query(c.id, "Verified")
        bot.send_message(c.message.chat.id, "✅ አባልነትዎ ተረጋግጧል። /start ይጻፉ።", reply_markup=menu())
    else:
        bot.answer_callback_query(c.id, "Channel-ን እባክዎ ይቀላቀሉ።", show_alert=True)

@bot.message_handler(content_types=["text", "photo"])
def receive(m):
    if not allowed(m): return
    uid, chat = m.from_user.id, m.chat.id
    if m.content_type == "text":
        t = m.text.strip()
        if t == "📢 Join Channel":
            bot.send_message(chat, CHANNEL_URL); return
        if t == "ℹ️ Help":
            bot.send_message(chat, "➕ Create SlipNet HTML ይጫኑ። /cancel ሂደቱን ያቆማል።"); return
        if t == "➕ Create SlipNet HTML":
            sessions[uid] = {"step":"title"}
            bot.send_message(chat, "የConfig ስም ያስገቡ። /cancel ለማቆም።"); return
    d = sessions.get(uid)
    if not d:
        if m.content_type == "text": bot.send_message(chat, "/start ይጻፉ።")
        return
    step = d["step"]
    if step == "title" and m.content_type == "text":
        d["title"] = m.text[:80]; d["step"]="desc"; bot.send_message(chat, "Description ያስገቡ።")
    elif step == "desc" and m.content_type == "text":
        d["desc"] = m.text[:250]; d["step"]="uri"; bot.send_message(chat, "SlipNet URI ያስገቡ። slipnet-enc:// በሚል መጀመር አለበት።")
    elif step == "uri" and m.content_type == "text":
        u=m.text.strip()
        if not u.startswith("slipnet-enc://") or len(u)>10000:
            bot.send_message(chat, "ትክክለኛ slipnet-enc:// URI ያስገቡ።"); return
        d["uri"]=u; d["step"]="creator"; bot.send_message(chat, "Creator name ያስገቡ።")
    elif step == "creator" and m.content_type == "text":
        d["creator"]=m.text[:80]; d["step"]="tg"; bot.send_message(chat, "Telegram link ያስገቡ፤ ከሌለ /skip ይጻፉ።")
    elif step == "tg" and m.content_type == "text":
        t=m.text.strip()
        if t=="/skip": d["tg"]=""; d["step"]="photo"; bot.send_message(chat, "Profile Photo ይላኩ፤ ካልፈለጉ /skip ይጻፉ።")
        elif t.startswith("https://t.me/") and len(t)<300:
            d["tg"]=t; d["step"]="photo"; bot.send_message(chat, "Profile Photo ይላኩ፤ ካልፈለጉ /skip ይጻፉ።")
        else: bot.send_message(chat, "https://t.me/ የሚጀምር Link ወይም /skip ይጻፉ።")
    elif step=="photo" and m.content_type=="photo":
        info=bot.get_file(m.photo[-1].file_id); raw=bot.download_file(info.file_path)
        if len(raw)>2_000_000:
            bot.send_message(chat, "ፎቶው ከ2MB በታች ይሁን ወይም /skip ይጻፉ።"); return
        d["photo"]="data:image/jpeg;base64,"+base64.b64encode(raw).decode()
        finish(m,d)
    elif step=="photo" and m.content_type=="text" and m.text.strip()=="/skip":
        d["photo"]=""; finish(m,d)
    else:
        bot.send_message(chat, "የተጠየቀውን መረጃ ይላኩ። /cancel ለማቆም።")

@app.get("/")
def health():
    return "SlipNet Config Bot is running", 200

@app.post("/telegram/<secret>")
def webhook(secret):
    if secret != SECRET or request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token"
    ) != SECRET:
        abort(403)

    try:
        update = telebot.types.Update.de_json(
            request.get_data(as_text=True)
        )
        logging.info("Telegram update received: %s", update.update_id)
        bot.process_new_updates([update])
        return "OK", 200
    except Exception:
        logging.exception("Webhook processing failed")
        return "ERROR", 500

bot.remove_webhook()
bot.set_webhook(url=f"{WEBHOOK_URL}/telegram/{SECRET}", secret_token=SECRET)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "10000")))
