
import os
import io
import html
import base64
import logging
import hmac

from flask import Flask, request, abort
import telebot
from telebot import types

# ==============================
# CONFIGURATION
# ==============================

TOKEN = os.environ["BOT_TOKEN"]
WEBHOOK_URL = os.environ["WEBHOOK_URL"].rstrip("/")
SECRET = os.environ["WEBHOOK_SECRET"]

CHANNELS = [
    ("@freeinternat10", "https://t.me/freeinternat10"),
    (
        "@Nur_Tunnel_free_ethiopian",
        "https://t.me/Nur_Tunnel_free_ethiopian"
    )
]

CHANNEL_URL = CHANNELS[0][1]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

bot = telebot.TeleBot(
    TOKEN,
    parse_mode="HTML",
    threaded=False
)

app = Flask(__name__)
sessions = {}


# ==============================
# HELPERS
# ==============================

def esc(value):
    return html.escape(str(value or ""), quote=True)


def member(uid):
    for channel, url in CHANNELS:
        try:
            status = bot.get_chat_member(
                channel, uid
            ).status

            if status not in (
                "creator",
                "administrator",
                "member"
            ):
                return False

        except Exception:
            logging.exception(
                "Membership check failed: %s",
                channel
            )
            return False

    return True


def join_kb():
    keyboard = types.InlineKeyboardMarkup()

    for i, (channel, url) in enumerate(CHANNELS, 1):
        keyboard.add(
            types.InlineKeyboardButton(
                f"📢 Join Channel {i}",
                url=url
            )
        )

    keyboard.add(
        types.InlineKeyboardButton(
            "✅ Verify Membership",
            callback_data="verify"
        )
    )

    return keyboard


def menu():
    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    keyboard.row("➕ Create SlipNet HTML")
    keyboard.row("📢 Join Channel", "ℹ️ Help")

    return keyboard


def allowed(message):
    if member(message.from_user.id):
        return True

    bot.send_message(
        message.chat.id,
        "🔒 Bot-ውን ለመጠቀም መጀመሪያ "
        "ሁለቱንም Channels ይቀላቀሉ።",
        reply_markup=join_kb()
    )

    return False


# ==============================
# HTML GENERATOR
# ==============================

def html_page(data):

    title = esc(data["title"])
    desc = esc(data["desc"])
    creator = esc(data["creator"])
    tg = esc(data["tg"])
    uri = esc(data["uri"])

    photo = data.get("photo")

    if not photo:
        photo = (
            "data:image/svg+xml;charset=utf-8,"
            "%3Csvg xmlns='http://www.w3.org/2000/svg' "
            "viewBox='0 0 120 120'%3E"
            "%3Ccircle cx='60' cy='60' r='55' "
            "fill='%230c2631'/%3E"
            "%3Ctext x='60' y='80' text-anchor='middle' "
            "font-size='65' fill='%2300f5c4'%3ES%3C/text%3E"
            "%3C/svg%3E"
        )

    tg_html = ""

    if tg:
        tg_html = (
            f'<a class="tg" href="{tg}" '
            f'target="_blank" rel="noopener">'
            f'Telegram: {tg}</a>'
        )

    channel_buttons = ""

    for i, (channel, url) in enumerate(CHANNELS, 1):
        channel_buttons += (
            f'<a class="channel" href="{esc(url)}" '
            f'target="_blank" rel="noopener">'
            f'📢 Join Channel {i}</a>'
        )

    return f'''<!DOCTYPE html>
<html lang="am">
<head>
<meta charset="utf-8">
<meta name="viewport"
content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#050d18">
<title>{title}</title>

<style>

:root {{
--a:#00f5c4;
--b:#438cff;
--c:#c34dff;
}}

* {{
box-sizing:border-box;
}}

body {{
margin:0;
min-height:100vh;
padding:24px 14px;
background:
radial-gradient(ellipse at 15% 5%,#12454b,transparent 45%),
radial-gradient(ellipse at 95% 20%,#32164c,transparent 43%),
#050d18;
color:#efffff;
font-family:system-ui,Arial,sans-serif;
}}

.orb {{
position:fixed;
width:180px;
height:180px;
border:1px solid #00f5c455;
border-radius:50%;
animation:float 9s ease-in-out infinite;
pointer-events:none;
}}

.o1 {{
top:8%;
left:-100px;
}}

.o2 {{
right:-110px;
bottom:12%;
animation-delay:-4s;
border-color:#bd55ff66;
}}

@keyframes float {{
50% {{
transform:translate(25px,-35px) scale(1.12);
}}
}}

.card {{
position:relative;
max-width:590px;
margin:15px auto;
padding:30px 22px;
background:linear-gradient(145deg,#0c2028ed,#09151fee);
border:1px solid #1b716c;
border-radius:28px;
text-align:center;
box-shadow:0 0 35px #00eac42a;
}}

.avatar-ring {{
width:132px;
height:132px;
margin:4px auto 18px;
padding:5px;
border-radius:50%;
background:conic-gradient(var(--a),var(--b),var(--c),var(--a));
animation:spin 5s linear infinite;
box-shadow:0 0 25px #00f5c477;
}}

.avatar {{
width:100%;
height:100%;
border-radius:50%;
object-fit:cover;
border:4px solid #08151e;
animation:counter 5s linear infinite;
}}

@keyframes spin {{
to {{transform:rotate(360deg);}}
}}

@keyframes counter {{
to {{transform:rotate(-360deg);}}
}}

h1 {{
font-size:clamp(23px,5vw,29px);
background:linear-gradient(90deg,var(--a),white,var(--c));
background-clip:text;
-webkit-background-clip:text;
color:transparent;
}}

.desc {{
color:#b6ced4;
line-height:1.65;
}}

.down {{
font-size:42px;
color:var(--a);
animation:bob 1.6s ease-in-out infinite;
}}

@keyframes bob {{
50% {{transform:translateY(9px);}}
}}

.import {{
display:block;
padding:21px 12px;
border-radius:17px;
text-decoration:none;
color:#03131a;
font-size:21px;
font-weight:950;
background:linear-gradient(
105deg,#00e9ae,#00baff,#b64cff,#00e9ae
);
background-size:250% 100%;
animation:flow 5s linear infinite;
box-shadow:0 0 20px #00eac466;
overflow-wrap:anywhere;
}}

@keyframes flow {{
to {{background-position:250% 0;}}
}}

.steps {{
display:grid;
grid-template-columns:repeat(3,1fr);
gap:9px;
margin:22px 0;
}}

.step {{
background:#102b34;
border:1px solid #24515a;
border-radius:14px;
padding:13px 5px;
color:#b9d0d7;
font-size:13px;
}}

.step b {{
display:block;
color:var(--a);
font-size:22px;
}}

.guide {{
margin:22px 0;
padding:18px 15px;
text-align:left;
border:1px solid #24515a;
border-radius:18px;
background:#102630dd;
}}

.guide h2 {{
text-align:center;
color:var(--a);
font-size:19px;
}}

.guide p {{
color:#b9d0d7;
font-size:13px;
line-height:1.6;
}}

.tip {{
padding:12px;
border-left:3px solid var(--a);
background:#00eac410;
color:#a9c5ce;
font-size:12px;
line-height:1.6;
}}

.profile {{
margin:24px 0 8px;
color:#91b6c0;
font-size:11px;
letter-spacing:3px;
font-weight:800;
}}

.creator {{
display:inline-block;
padding:10px 22px;
border:1px solid #00f5c477;
border-radius:999px;
color:#00f5c4;
font-size:23px;
font-weight:950;
background:#00f5c416;
overflow-wrap:anywhere;
}}

.tg {{
display:block;
color:var(--a);
font-weight:800;
overflow-wrap:anywhere;
margin:14px 0;
}}

.credit {{
border-top:1px solid #24515a;
margin-top:22px;
padding-top:17px;
color:#9fb8c0;
font-size:13px;
}}

.channel {{
display:block;
margin-top:12px;
padding:13px 18px;
border:1px solid #00f5c4;
border-radius:12px;
color:#00f5c4;
text-decoration:none;
font-weight:800;
}}

.note {{
font-size:12px;
color:#829ca6;
line-height:1.55;
}}

</style>
</head>

<body>

<div class="orb o1"></div>
<div class="orb o2"></div>

<main class="card">

<div class="avatar-ring">
<img class="avatar" src="{photo}" alt="Creator profile">
</div>

<h1>{title} ✦</h1>

<p class="desc">{desc}</p>

<div class="down">↓</div>

<a class="import" href="{uri}">
⚡ IMPORT TO SLIPNET
</a>

<div class="steps">
<div class="step"><b>01</b>Open config</div>
<div class="step"><b>02</b>Import to SlipNet</div>
<div class="step"><b>03</b>Connect</div>
</div>

<section class="guide">

<h2>📘 Import እንዴት ይደረጋል?</h2>

<p>
<b>1.</b> IMPORT TO SLIPNET ይጫኑ።<br>
<b>2.</b> Android ከጠየቀ SlipNet ይምረጡ።<br>
<b>3.</b> በApp-ው ውስጥ Import ያረጋግጡ።<br>
<b>4.</b> አጠቃቀሙ የተፈቀደልዎ ከሆነ Connect ይጫኑ።
</p>

<div class="tip">
<b>SlipNet ካልከፈተ?</b><br>
App-ው መጫኑን ያረጋግጡ።
HTML-ውን Chrome ውስጥ ይክፈቱ።
Android ወይም App ስሪቱ URI-ውን ላይደግፍ ይችላል።
</div>

</section>

<div class="profile">✦ CREATOR INFORMATION ✦</div>

<div class="creator">{creator}</div>

{tg_html}

<div class="credit">
SLIPNET CONFIG · ፈጣሪ፦ {creator}
</div>

{channel_buttons}

<p class="note">
Share configs only with people you authorize.
The import link may provide access to a service.
</p>

</main>
</body>
</html>'''


# ==============================
# FINISH / SEND HTML
# ==============================

def finish(message, data):

    try:
        content = html_page(data).encode("utf-8")

        filename = "".join(
            c if c.isalnum() or c in "-_" else "-"
            for c in data["title"]
        )[:40] or "SlipNet-Config"

        file_object = io.BytesIO(content)
        file_object.name = filename + ".html"

        bot.send_document(
            message.chat.id,
            file_object,
            caption=(
                "✅ HTML ፋይልዎ ተዘጋጅቷል።\n"
                "Chrome ወይም Browser ውስጥ ይክፈቱት።"
            )
        )

        bot.send_message(
            message.chat.id,
            "🎉 ሌላ Config ለመፍጠር ቁልፉን ይጫኑ።",
            reply_markup=menu()
        )

    except Exception:
        logging.exception("HTML generation failed")

        bot.send_message(
            message.chat.id,
            "❌ HTML ማዘጋጀት አልተቻለም። "
            "እባክዎ እንደገና ይሞክሩ።"
        )

    finally:
        sessions.pop(message.from_user.id, None)


# ==============================
# COMMANDS
# ==============================

@bot.message_handler(commands=["start"])
def start(message):

    if allowed(message):
        bot.send_message(
            message.chat.id,
            "👋 <b>SlipNet Config Studio</b>\n"
            "የራስዎን HTML ፋይል ይፍጠሩ።",
            reply_markup=menu()
        )


@bot.message_handler(commands=["cancel"])
def cancel(message):

    sessions.pop(message.from_user.id, None)

    bot.send_message(
        message.chat.id,
        "ሂደቱ ተሰርዟል።",
        reply_markup=menu()
    )


@bot.callback_query_handler(
    func=lambda call: call.data == "verify"
)
def verify(call):

    try:
        if member(call.from_user.id):

            bot.answer_callback_query(
                call.id,
                "Verified successfully!"
            )

            bot.send_message(
                call.message.chat.id,
                "✅ አባልነትዎ ተረጋግጧል። /start ይጻፉ።",
                reply_markup=menu()
            )

        else:
            bot.answer_callback_query(
                call.id,
                "ሁለቱንም Channels ይቀላቀሉ።",
                show_alert=True
            )

    except Exception:
        logging.exception("Verify error")
        bot.answer_callback_query(
            call.id,
            "Verification error. Try again."
        )


# ==============================
# MAIN MESSAGE HANDLER
# ==============================

@bot.message_handler(content_types=["text", "photo"])
def receive(message):

    if not allowed(message):
        return

    uid = message.from_user.id
    chat = message.chat.id

    if message.content_type == "text":

        text = message.text.strip()

        if text == "📢 Join Channel":
            bot.send_message(
                chat,
                "📢 ሁለቱንም Channels ይቀላቀሉ።",
                reply_markup=join_kb()
            )
            return

        if text == "ℹ️ Help":
            bot.send_message(
                chat,
                "➕ Create SlipNet HTML ይጫኑ።\n"
                "/cancel - ሂደቱን ለማቆም።\n"
                "/skip - Profile Photo ለመዝለል።"
            )
            return

        if text == "➕ Create SlipNet HTML":
            sessions[uid] = {"step": "title"}

            bot.send_message(
                chat,
                "የConfig ስም ያስገቡ።\n"
                "/cancel ለማቆም።"
            )
            return

    data = sessions.get(uid)

    if not data:
        if message.content_type == "text":
            bot.send_message(chat, "/start ይጻፉ።")
        return

    step = data["step"]

    # TITLE
    if step == "title" and message.content_type == "text":

        value = message.text.strip()

        if not value:
            bot.send_message(chat, "የConfig ስም ያስገቡ።")
            return

        data["title"] = value[:80]
        data["step"] = "desc"

        bot.send_message(chat, "Description ያስገቡ።")

    # DESCRIPTION
    elif step == "desc" and message.content_type == "text":

        data["desc"] = message.text[:250]
        data["step"] = "uri"

        bot.send_message(
            chat,
            "SlipNet URI ያስገቡ።\n"
            "slipnet-enc:// በሚል መጀመር አለበት።"
        )

    # URI
    elif step == "uri" and message.content_type == "text":

        value = message.text.strip()

        if (
            not value.startswith("slipnet-enc://")
            or len(value) > 10000
        ):
            bot.send_message(
                chat,
                "ትክክለኛ slipnet-enc:// URI ያስገቡ።"
            )
            return

        data["uri"] = value
        data["step"] = "creator"

        bot.send_message(chat, "Creator name ያስገቡ።")

    # CREATOR
    elif step == "creator" and message.content_type == "text":

        value = message.text.strip()

        if not value:
            bot.send_message(chat, "Creator name ያስገቡ።")
            return

        data["creator"] = value[:80]
        data["step"] = "tg"

        bot.send_message(
            chat,
            "Telegram link ያስገቡ፤ "
            "ከሌለ /skip ይጻፉ።"
        )

    # TELEGRAM LINK
    elif step == "tg" and message.content_type == "text":

        value = message.text.strip()

        if value == "/skip":

            data["tg"] = ""
            data["step"] = "photo"

            bot.send_message(
                chat,
                "Profile Photo ይላኩ፤ "
                "ካልፈለጉ /skip ይጻፉ።"
            )

        elif (
            value.startswith("https://t.me/")
            and len(value) < 300
        ):

            data["tg"] = value
            data["step"] = "photo"

            bot.send_message(
                chat,
                "Profile Photo ይላኩ፤ "
                "ካልፈለጉ /skip ይጻፉ።"
            )

        else:
            bot.send_message(
                chat,
                "https://t.me/ የሚጀምር Link "
                "ወይም /skip ይጻፉ።"
            )

    # PROFILE PHOTO
    elif step == "photo":

        # Skip photo and generate HTML
        if (
            message.content_type == "text"
            and message.text.strip() == "/skip"
        ):
            data["photo"] = None
            finish(message, data)
            return

        # Receive profile photo
        elif message.content_type == "photo":

            try:
                photo_id = message.photo[-1].file_id

                file_info = bot.get_file(photo_id)

                image_data = bot.download_file(
                    file_info.file_path
                )

                if len(image_data) > 3 * 1024 * 1024:
                    bot.send_message(
                        chat,
                        "ፎቶው በጣም ትልቅ ነው። "
                        "እባክዎ ትንሽ ፎቶ ይላኩ "
                        "ወይም /skip ይጻፉ።"
                    )
                    return

                encoded = base64.b64encode(
                    image_data
                ).decode("ascii")

                data["photo"] = (
                    "data:image/jpeg;base64," + encoded
                )

                finish(message, data)
                return

            except Exception:
                logging.exception("Profile photo error")

                bot.send_message(
                    chat,
                    "❌ ፎቶውን ማንበብ አልተቻለም።\n"
                    "እንደገና ይላኩ ወይም /skip ይጻፉ።"
                )
                return

        else:
            bot.send_message(
                chat,
                "Profile Photo ይላኩ ወይም /skip ይጻፉ።"
            )

    else:
        bot.send_message(
            chat,
            "የሚቀጥለውን መረጃ ያስገቡ።"
        )


# ==============================
# WEBHOOK
# ==============================

@app.get("/")
def health():
    return "SlipNet Config Bot is running!", 200


@app.post("/telegram/" + SECRET)
def telegram_webhook():

    received_secret = request.headers.get(
        "X-Telegram-Bot-Api-Secret-Token",
        ""
    )

    if not hmac.compare_digest(
        received_secret,
        SECRET
    ):
        abort(403)

    payload = request.get_json(silent=True)

    if not payload:
        abort(400)

    try:
        update = types.Update.de_json(payload)
        bot.process_new_updates([update])

    except Exception:
        logging.exception("Webhook processing error")
        abort(500)

    return "OK", 200


# ==============================
# SET WEBHOOK
# ==============================

try:
    result = bot.set_webhook(
        url=f"{WEBHOOK_URL}/telegram/{SECRET}",
        secret_token=SECRET,
        allowed_updates=[
            "message",
            "callback_query"
        ]
    )

    logging.info("Webhook setup result: %s", result)

except Exception:
    logging.exception("Webhook setup failed")
