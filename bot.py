import asyncio
import json
import os
from telegram import InputMediaVideo
from flask import Flask
from threading import Thread

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.error import TelegramError
from telegram.ext import (Application, CallbackQueryHandler, CommandHandler,
                          ContextTypes, MessageHandler, filters)

# ========== SETTINGS ==========
BOT_TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = 6810142225
GROUP_ID = -5353132886
UPI_ID = "kingbano@fam"


PACKS = ["💖CHILD POM • ₹75", "🌟GAYY MIX • ₹45", "💝INSTA LEAK •₹55",
         "💎UNCLE ANTY •₹35", "💫SNAPCHAT•₹40", "🎀R@PE • ₹55",
         "🍫DESI MAAL • ₹35","🔥SHUBHASHREE •₹35","💗SPIDERMAN •₹29",
         "🔥CP+MOM SON •₹120", "💝VIP-1 •₹119", "💫ALL IN ONE •₹250",]
PRICES = {"1": 75, "2": 45, "3": 55,
"4": 35, "5": 40, "6": 55, "7": 35,
"8": 35, "9": 29, "10": 120, "11": 119, "12": 250,}
DELETE_AFTER = 15  # seconds

WELCOME ="""🥂Premium Collection🥂

PREMIUM ADULT COLLECTION
UNLOCKED🫶🫶

HD + Ultra-Fresh Videos Available Now

💦Mom-Son Fantasy
💦Brother-Sister Taboo
💦Aunty & Bhabhi Desi Hot
💦Teen Indian (18+)
💦Instagram Reels Stars
💦Desi Bhabhi & Aunty Series
💦Foreigner & International
💦Hardcore & Roleplay Collection
💦CH*LD-P*RN
SLEEPING💦💦
All Categories in One Package
Full HD Quality✨
Instant Delivery✨
100% Working & Updated Links✨

  
👇FREE CHANNEL👇
https://t.me/+5LRayEKJO3Q0NDY1"""
MENU_NOTE = "Delivery: instant after verification."
AFTER_VIDEO = "Preview ended. Tap Confirm to buy this pack."
AFTER_TEXTS = {
    "1": """YOUR SELECTED PACK IS👇🏻👇🏻
CHILD POM🌚🫰🏻

Price
₹75💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "2": """YOUR SELECTED PACK IS👇🏻👇🏻
GAYY MIX🌚❤️

Price
₹45💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "3": """YOUR SELECTED PACK IS👇🏻👇🏻
INSTA LEAK🌚❣️

Price
₹55💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "4": """YOUR SELECTED PACK IS👇🏻👇🏻
UNCLE ANTY🌚💋

Price
₹35💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "5": """YOUR SELECTED PACK IS👇🏻👇🏻
SNAPCHAT 🌚💋

Price
₹40💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "6": """YOUR SELECTED PACK IS👇🏻👇🏻
R@PE 🌚💋

Price
₹55💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "7": """YOUR SELECTED PACK IS👇🏻👇🏻
DESI MAAL🌚💖

Price
₹35💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "8": """YOUR SELECTED PACK IS👇🏻👇🏻
SHUBHASHREE 🌚

Price
₹35💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
    "9": """YOUR SELECTED PACK IS👇🏻👇🏻
SPIDER MAN 🌚💋

Price
₹29💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 2000+ VIDEOS AND 500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
  "10": """YOUR SELECTED PACK IS👇🏻👇🏻
CP+MOM SON🌚🫰🏻

Price
₹120💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 30000+ VIDEOS AND 1500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
  "11": """YOUR SELECTED PACK IS👇🏻👇🏻
VIP- 1🌚🫰🏻

Price
₹119💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 10000+ VIDEOS AND 700+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
  "12": """YOUR SELECTED PACK IS👇🏻👇🏻
ALL IN ONE 🌚🫰🏻

Price
₹250💸

DESCRIPTION:-
NOTE VIDEOS FILE EK ALAG GROUP ME HAI 50000+ VIDEOS AND 3500+ PHOTOS 📷

NOTE :- LINK PAYMENT SCREENSHOT KE BAAD TURANT YHA AVAILABLE HO JAYE GI..!💋""",
}
PAY_TEXT = "Pay to this UPI ID: {upi}\nThen tap Send Screenshot."
ASK_SHOT = "Send your payment screenshot here as a photo."
FINAL = "Screenshot received. Admin will verify it soon."
HOW_TO = """📖 How To Use

1️⃣ Tap a pack 📦
2️⃣ Pay to the UPI shown 💳
3️⃣ Send payment screenshot 📸
4️⃣ Admin verifies ✅
5️⃣ Get your pack 🎁

⚡ Delivery: instant after verification"""
# ==============================

DATA_FILE = "data.json"
data = {"videos": {
    "1": [
        "BAACAgUAAxkBAAICDWsqVDNQhwJvjeB3f_yzTPjfGG2zAAKRJgACYmNIVer14jd908JnPQQ",
        "BAACAgUAAxkBAAICImsqie9qRMaLdvJ6ciLAMBYRk1ICAAKSJgACYmNIVaKN_PQXOUeLPQQ",
        "BAACAgUAAxkBAAICJWsqihrL0ByAtk1ClbuFFPRHBQABtQAClCYAAmJjSFWQ8sepg0Lz1D0E",
        "BAACAgUAAxkBAAICKGsqiuQ5j7_2gUDZRK5FB8AhvrnyAAIwIgACO8RIVYS4m48Tph3BPQQ",
        "BAACAgUAAxkBAAICKWsqiuQAAS9p1rhiqYEaMhvUk1td2gACMSIAAjvESFWafU1l2QjmJz0E",
        "BAACAgUAAxkBAAICKmsqiuRkwBZ2u4LHcpS9coqK8-QkAAIzIgACO8RIVfSTxyWnzVNcPQQ",
        "BAACAgUAAxkBAAICK2sqiuTZs5KYH9I8IHmMpS2BxJuLAAI1IgACO8RIVQwIL4CVeOF7PQQ",
    ],
    "2": [
        "BAACAgUAAxkBAAOaayoFKWsipUcUtW0C0OBXm4yvNGgAAsYmAAJiY0hVPnUOT9SNMd09BA",
        "BAACAgUAAxkBAAObayoFKdkOxdF1xF3QqK1IzhFYKggAAscmAAJiY0hVgBgLGf24gYQ9BA",
        "BAACAgUAAxkBAAOcayoFKSZ1wLS0LXRFY4woJGsvRyEAAsgmAAJiY0hVNQABS11EfsbUPQQ",
        "BAACAgUAAxkBAAOdayoFKWxhw7H_v4tmMfmxz0OXO9sAAskmAAJiY0hVROzDV205pDk9BA",
        "BAACAgUAAxkBAAOeayoFKfxIssoW_HIVo77JIU3RWmkAAsomAAJiY0hVbYgXtq2HPX89BA",
    ],
    "3": [
        "BAACAgUAAxkBAAO0ayoGVom-mULynm6J4sijET2o3x8AAtgmAAJiY0hVxAyxVAPwNME9BA",
        "BAACAgUAAxkBAAO3ayoGd3h5ne5CGtarAyr46NePoFEAAtcmAAJiY0hVrEru5m6JUo09BA",
        "BAACAgUAAxkBAAO6ayoGhtgdmXaUdStpSWpxFoMRFucAAtkmAAJiY0hVeTgDKgFvXYE9BA",
        "BAACAgUAAxkBAAO9ayoGkxNcrYKXrjWeIoSjnI33JOoAAtomAAJiY0hV2rXYbfI9bMc9BA",
        "BAACAgUAAxkBAAICSWsqi6wz1FW9IXiLr6wdBFfnq4HGAALbJgACYmNIVcvYQjIjz2qdPQQ",
        "BAACAgUAAxkBAAPFayoGyF_Lfw7Wnnip96aatQkrcRQAAt0mAAJiY0hVRNhrU0OXWz49BA",
    ],
    "4": [
        "BAACAgUAAxkBAAIBA2sqCOLUe4i3ZtVZ4-zVBsrX6OgDAALnJgACYmNIVSowCBhSBscyPQQ",
        "BAACAgUAAxkBAAIBBmsqCPNQmgWOXUJCAX-NFEUmjHPaAALoJgACYmNIVbmN-eUFJCw-PQQ",
        "BAACAgUAAxkBAAIBCWsqCQYZ6BHwS5_Tcpb-rCrBydy6AALpJgACYmNIVbHNKveotdRcPQQ",
        "BAACAgUAAxkBAAIBDGsqCSK4Gc4a9zJyfh9aq82-jSgkAALrJgACYmNIVWziicXJMiyKPQQ",
        "BAACAgUAAxkBAAIBEmsqCUNPI6ikjAABYf5mfYT1jRs5LQAC7CYAAmJjSFXH_LzeF-bqsT0E",
        "BAACAgUAAxkBAAIBFWsqCV_QCs2Nky1XV0igQEXT790QAALtJgACYmNIVcI3rsKQ1BOkPQQ",
        "BAACAgUAAxkBAAIBGGsqCW37I3GEFzYyTLUt5WkIVEbaAALuJgACYmNIVQUy51458JdgPQQ",
    ],
    "5": [
        "BAACAgUAAxkBAAPrayoH6sTEdYaKbkmkwi-qhsA1xIYAAt8mAAJiY0hVtWyr1ExEiZg9BA",
        "BAACAgUAAxkBAAPoayoH2Fxu_MILghsP3XFUgeignM8AAt4mAAJiY0hVS5GuFHiWJ_I9BA",
        "BAACAgUAAxkBAAPuayoICF1WuSIQZjs_V-qV1e8V9y8AAuAmAAJiY0hVWXbdvQ0Q37A9BA",
        "BAACAgUAAxkBAAPxayoIJ6iAXkBDs9dh96tntZwsYw4AAuEmAAJiY0hVWXNcM4wh7xM9BA",
        "BAACAgUAAxkBAAP0ayoIOGxPrif-9zACZj-ZeqY7h2MAAuImAAJiY0hVsKB7z4aCcQE9BA",
        "BAACAgUAAxkBAAP3ayoIbAT6LViUN5R-ds1UUXfnNV0AAuMmAAJiY0hVYqKyNMXAaug9BA",
        "BAACAgUAAxkBAAP6ayoIewFn8Ea8sHT1ePNLUhmOuvgAAuQmAAJiY0hVTkHDlNFecHk9BA",
        "BAACAgUAAxkBAAP9ayoIiSer9AAB2ECC8ibT-CEvUjHjAALlJgACYmNIVRL8ymA5DloVPQQ",
        "BAACAgUAAxkBAAIBAAFrKgichI40oCDkwG3DB0JEq9G7KQAC5iYAAmJjSFVO2iTvzju-GD0E",
    ],
    "6": [
      "BAACAgUAAxkBAAECND9rNT6qGn9bJRw86p7YBBowJBSRmAACpSEAApKmmVWvtsMelMkywT0E",
      "BAACAgUAAxkBAAECNEBrNT6qoak5Zhb6HEY2Qk0N-INKaAACpiEAApKmmVWw_gxL_ZVd0D0E",
      "BAACAgUAAxkBAAECNEFrNT6qKcVyX-dtrqgbFzQEtRd_qAACpyEAApKmmVXRrqONX-FvOD0E",
    ],
    "7": [
        "BAACAgUAAxkBAAPIayoG6Fh0YEdKUL7Jc33R8eRSAqUAAtAmAAJiY0hVEzEPQ5nyG6k9BA",
        "BAACAgUAAxkBAAPLayoG90UriiHmpBLJy5s4k3xKTK0AAtEmAAJiY0hVx26RxWxY6f89BA",
        "BAACAgUAAxkBAAPOayoHBWRsqxTSbsE1bgvVKos0I_UAAtImAAJiY0hV8QQSRgLqieM9BA",
        "BAACAgUAAxkBAAPRayoHF8mPB_f1_Z35JiZhWpUrUMMAAtMmAAJiY0hVGcOQjOdib9o9BA",
        "BAACAgUAAxkBAAPkayoHoGLmP71bQ2KxKER2-4TZ3-UAAtUmAAJiY0hVza3dfJtPEtg9BA",
        "BAACAgUAAxkBAAPUayoHRFUI1sNayGfZjrrcW4VKAZoAAtQmAAJiY0hVtLqmkQ5y49o9BA",
    ],
    "8": [
        "BAACAgUAAxkBAAIBR2sqC5_U6ct0-kGW8dkeLRjRmmpnAAMnAAJiY0hVecL-tGnUfsI9BA",
        "BAACAgUAAxkBAAIBSmsqC7Su1DBMnL9yJbv4rF4GCUBuAAIBJwACYmNIVUEkSQZvu3Q0PQQ",
        "BAACAgUAAxkBAAIBTWsqC8ksBV0306625It-Rz9s73EnAAICJwACYmNIVR7Cm9CNUBNrPQQ",
        "BAACAgUAAxkBAAIBUGsqC9l68gg82-z_sDo-JEmlPOhnAAIDJwACYmNIVSCsP9ZzivLkPQQ",
        "BAACAgUAAxkBAAIBU2sqC-brsx21O3S-SMcwISjohPBwAAIEJwACYmNIVQ_2Ya34_SHyPQQ",
        "BAACAgUAAxkBAAIBVmsqC_RI2noXjHKnIMNgUEkBKzuSAAIFJwACYmNIVaoJWp24ridTPQQ",
    ],
    "9": [
        "BAACAgUAAxkBAAIDMWsqn1kcQy_3SBPOt6klAAEIGt0MAQACcywAAm8lMFURsB_qfL99yD0E",
        "BAACAgUAAxkBAAIDMmsqn1nSzmE-aX9KuppiFCVsIPg5AAJ5LAACbyUwVaS-RtzoOUlxPQQ",
        "BAACAgUAAxkBAAIDM2sqn1kY1LnYNN42zLS1x8RPzL9aAAJ6LAACbyUwVfAGuEy1yCGSPQQ",
        "BAACAgUAAxkBAAIDNGsqn1knkQLr58N1kUb1RvH_B-oSAAJ9LAACbyUwVc0Ou3xS03i9PQQ",
    ],
      "10": [
        "BAACAgUAAxkBAAKnYmswIgpVpSiRVcWR0XK7kpEY0eq_AALEIgACBWeAVWfv2ul-HrioPQQ",
        "BAACAgUAAxkBAAKnY2swIgog1TtWei5lSSvsyBI_V7GwAALIIgACBWeAVQPo9r7dBxmaPQQ",
        "BAACAgUAAxkBAAKnZGswIgoalLJpLeaoEIEqo9UcTmSAAALJIgACBWeAVdscnbzhAAGx9j0E",
        "BAACAgUAAxkBAAKnZWswIgq8SQSkp__3K3uHKyEDuHgHAALMIgACBWeAVcnQ5-kAAaybgD0E",
        "BAACAgUAAxkBAAKnZmswIgrEvUICixhLQWveTTV-AAFiPQACzSIAAgVngFX2rYy1LXgtIj0E",
        "BAACAgUAAxkBAAKnZ2swIgqQ7LVAcHtYoXW0RLmKazIyAALOIgACBWeAVev4oKBFBvnhPQQ",
        "BAACAgUAAxkBAAKnaGswIgqdtGXUDeW4-2q3qOGVzBw1AALPIgACBWeAVeQ6B2CENtoTPQQ",
    ],
    "11": [
        "BAACAgUAAxkBAAKnUmswHJuLg2xFzXsVF1oAAaHoPqJfdgACuCIAAgVngFW9lHVYg_G_oD0E",
        "BAACAgUAAxkBAAKnUGswHJvJ_ya4i3C2oGhSITPollTIAAKsIgACBWeAVSzFMBvpbFbfPQQ",
        "BAACAgUAAxkBAAKnUWswHJuMLvXb7FWur1vY-5iW3EZ_AAKtIgACBWeAVS7uoMvxm17WPQQ",
    ],
    "12": [
        "BAACAgUAAxkBAAKll2swDDtCoEneZlRgprMNtgvdar6hAAKiIgACBWeAVVU40VpV8H8QPQQ",
        "BAACAgUAAxkBAAKlmGswDDuaGckWVmXBkCFZxnNzrv88AAKjIgACBWeAVWOrpiAtthI1PQQ",
        "BAACAgUAAxkBAAKlmWswDDvi0_C7bXygJjf5tSiJJFoEAAKkIgACBWeAVQxohemwHiqVPQQ",
        "BAACAgUAAxkBAAKlmmswDDuSDLY4uxVzoemqkjH8CbLMAAKlIgACBWeAVQlhBW3j85UWPQQ",
        "BAACAgUAAxkBAAKlm2swDDu-vg2_tA5tXhOpYzrOEQrMAAKmIgACBWeAVa15ZI7rgH9YPQQ",
        "BAACAgUAAxkBAAKlnGswDDsDW2B57Vlxyfu0bW91ikapAAKnIgACBWeAVVwJYXx0-xEdPQQ",
        "BAACAgUAAxkBAAKlnWswDDsQzJbxAfelirPx6vUAAbVp3gACqCIAAgVngFW-CzCljIvfSz0E",
        "BAACAgUAAxkBAAKlnmswDDtylUaLjfWJGlEt1NzqZSDnAAKpIgACBWeAVVofnYeRiH2XPQQ",
        "BAACAgUAAxkBAAKln2swDDsbJRSSbwKPq5nQI-9WTpumAAKqIgACBWeAVQfHUGANGDtGPQQ",
        "BAACAgUAAxkBAAKmDWswELsqeA5pjh_EElimufV3vFeLAAKyIgACBWeAVYjSPs-mB2_yPQQ",
    ],
}, "links": {},
    "image": "",
    "bought": {}}
if os.path.exists(DATA_FILE):
    with open(DATA_FILE) as f:
        data.update(json.load(f))


def save():
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)


def button(text, action, color=None):
    return InlineKeyboardButton(text, callback_data=action,
                                api_kwargs={"style": color} if color else None)


def keyboard(*rows):
    return InlineKeyboardMarkup(list(rows))


def back():
    return button("🔙Back", "menu")


def menu():
    packs = [button(name, f"pack:{i}", "primary") for i, name in enumerate(PACKS, 1)]
    rows = [packs[i:i + 2] for i in range(0, len(packs), 2)]
    rows.append([button("How To Use", "how", "success"),
                 button("Report Issue", "report", "danger")])
    rows.append([InlineKeyboardButton("📸 Proof", url="https://t.me/+TgBnYoCCO1c3Y2U1", api_kwargs={"style": "primary"})])
    return keyboard(*rows)


async def remove(bot, chat_id, message_id):
    try:
        await bot.delete_message(chat_id, message_id)
    except TelegramError:
        pass


async def remove_later(bot, chat_id, ids):
    await asyncio.sleep(DELETE_AFTER)
    for message_id in ids:
        await remove(bot, chat_id, message_id)


async def show_menu(chat_id, context):
    old = context.chat_data.get("menu")
    text = f"{WELCOME}\n\n{MENU_NOTE}"
    sent = await context.bot.send_message(chat_id, text, reply_markup=menu())
    context.chat_data["menu"] = sent.message_id
    if old:
        await remove(context.bot, chat_id, old)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.pop("waiting", None)
    chat_id = update.effective_chat.id
    last = update.message.message_id
    # new menu first, so the chat is never empty
    await show_menu(chat_id, context)
    for pack in data["bought"].get(str(chat_id), []):
        link = data["links"].get(pack)
        if link:
            await context.bot.send_message(
                chat_id, f"Your {PACKS[int(pack) - 1]}: {link}", protect_content=True)
    try:
        await context.bot.delete_messages(chat_id, list(range(max(1, last - 99), last + 1)))
    except TelegramError:
        pass


async def preview(chat_id, pack, old_id, context):
    sent = []
    try:
        videos = data["videos"].get(pack, [])[:10]
        if len(videos) == 1:
            sent.append(await context.bot.send_video(
                chat_id, videos[0], protect_content=True, has_spoiler=True))
        elif videos:
            sent.extend(await context.bot.send_media_group(
                chat_id, [InputMediaVideo(v, has_spoiler=True) for v in videos],
                protect_content=True))
        timer = None
        if sent:
            timer = await context.bot.send_message(chat_id, f"⏳ {DELETE_AFTER}")
            sent.append(timer)
        await context.bot.send_message(
            chat_id, AFTER_TEXTS.get(pack, AFTER_VIDEO),
            reply_markup=keyboard([button("✅ Confirm", f"buy:{pack}", "success"), back()]))
        await remove(context.bot, chat_id, old_id)
        if timer:
            for left in range(DELETE_AFTER - 1, -1, -1):
                await asyncio.sleep(1)
                try:
                    await timer.edit_text(f"⏳ {left}" if left else "💥")
                except TelegramError:
                    pass
    finally:
        for message in sent:
            await remove(context.bot, chat_id, message.message_id)
        context.user_data["busy"] = False


async def admin_button(q, action, arg, context):
    user_id, pack = arg.split(":")
    if action == "ok":
        link = data["links"].get(pack)
        if not link:
            return await context.bot.send_message(GROUP_ID, f"No link set. Use /setlink {pack} <link>")
        await context.bot.send_message(
            int(user_id), f"Payment verified ✅\nYour pack: {link}", protect_content=True)
        bought = data["bought"].setdefault(user_id, [])
        if pack not in bought:
            bought.append(pack)
            save()
        result = "✅ Approved"
    else:
        await context.bot.send_message(int(user_id), "Payment not verified. Send /start and use Report Issue.")
        result = "❌ Rejected"
    await q.edit_message_caption(f"{q.message.caption}\n\n{result} by {q.from_user.first_name}")


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    action, _, arg = q.data.partition(":")
    chat_id = q.message.chat.id

    if action in ("ok", "no"):
        if chat_id == GROUP_ID:
            await admin_button(q, action, arg, context)
        return

    context.user_data.pop("waiting", None)
    old_id = q.message.message_id

    if action == "pack":
        if not context.user_data.get("busy"):
            context.user_data["busy"] = True
            context.application.create_task(preview(chat_id, arg, old_id, context))
        return

    if action == "menu":
        await show_menu(chat_id, context)
    elif action == "how":
        await context.bot.send_message(chat_id, HOW_TO, reply_markup=keyboard([back()]))
    elif action == "report":
        context.user_data["waiting"] = "report"
        await context.bot.send_message(chat_id, "Type your issue in one message.",
                                       reply_markup=keyboard([back()]))
    elif action == "buy":
        text = PAY_TEXT.format(upi=UPI_ID)
        keys = keyboard([button("📸 Send Your Screenshot", f"shot:{arg}", "success"), back()])
        if data["image"]:
            await context.bot.send_photo(chat_id, data["image"], caption=text, reply_markup=keys)
        else:
            await context.bot.send_message(chat_id, text, reply_markup=keys)
    elif action == "shot":
        context.user_data["waiting"] = "shot"
        context.user_data["pack"] = arg
        await context.bot.send_message(
            chat_id,
            f"📸 Send Payment Screenshot\n\n💰 ₹{PRICES[arg]}\n\n"
            "Upload the screenshot of your successful payment here as a photo.",
            reply_markup=keyboard([button("❌ Cancel", "cancel", "danger")]))
    elif action == "cancel":
        await context.bot.send_message(
            chat_id, "❌ Payment cancelled.",
            reply_markup=keyboard([button("🚀 Start", "menu", "success")]))
    await remove(context.bot, chat_id, old_id)


async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    m = update.message
    user = update.effective_user
    who = f"{user.full_name} (@{user.username or 'no username'})\nID: {user.id}"
    waiting = context.user_data.get("waiting")

    if waiting == "shot" and m.photo:
        pack = context.user_data["pack"]
        await context.bot.send_photo(
            GROUP_ID, m.photo[-1].file_id,
            caption=f"Payment: {PACKS[int(pack) - 1]}\n{who}",
            reply_markup=keyboard([button("Approve", f"ok:{user.id}:{pack}", "success"),
                                   button("Reject", f"no:{user.id}:{pack}", "danger")]))
        context.user_data.pop("waiting")
        await m.reply_text(FINAL, reply_markup=keyboard([back()]))
    elif waiting == "report" and m.text:
        await context.bot.send_message(GROUP_ID, f"Issue from {who}\n\n{m.text}"[:4000])
        context.user_data.pop("waiting")
        await m.reply_text("Your issue was sent to admin.", reply_markup=keyboard([back()]))
    elif user.id != ADMIN_ID:
        await m.reply_text("Send /start to see the menu.")


async def group_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    original = update.message.reply_to_message
    for line in (original.text or original.caption or "").splitlines():
        if line.startswith("ID: "):
            await context.bot.send_message(int(line[4:]), f"Admin: {update.message.text}")
            return


async def show_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"ID: {update.effective_chat.id}")


async def add_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    m = update.message
    target = m.reply_to_message
    if not (context.args and target and target.video):
        return await m.reply_text("Reply to a video with: /add 1")
    videos = data["videos"].setdefault(context.args[0], [])
    videos.append(target.video.file_id)
    save()
    await m.reply_text(target.video.file_id)


async def clear_videos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("Use: /clear 1")
    data["videos"].pop(context.args[0], None)
    save()
    await update.message.reply_text("Cleared.")


async def set_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 2:
        return await update.message.reply_text("Use: /setlink 1 https://...")
    data["links"][context.args[0]] = context.args[1]
    save()
    await update.message.reply_text("Link saved.")


async def set_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    target = update.message.reply_to_message
    if not (target and target.photo):
        return await update.message.reply_text("Reply to a photo with: /setimage")
    data["image"] = target.photo[-1].file_id
    save()
    await update.message.reply_text(data["image"])


async def set_welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    parts = update.message.text.split(None, 1)
    if len(parts) < 2:
        return await update.message.reply_text("Use: /setwelcome Your message")
    data["welcome"] = parts[1]
    save()
    await update.message.reply_text("Welcome message saved.")


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    private = filters.ChatType.PRIVATE
    admin = filters.User(ADMIN_ID) & private

    app.add_handler(CommandHandler("start", start, filters=private))
    app.add_handler(CommandHandler("id", show_id))
    for name, func in [("add", add_video), ("clear", clear_videos), ("setlink", set_link),
                       ("setimage", set_image), ("setwelcome", set_welcome)]:
        app.add_handler(CommandHandler(name, func, filters=admin))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(
        filters.Chat(GROUP_ID) & filters.REPLY & filters.TEXT & ~filters.COMMAND, group_reply))
    app.add_handler(MessageHandler(private & ~filters.COMMAND, on_message))
    asyncio.set_event_loop(asyncio.new_event_loop())
    app.run_polling()

# ===== REPORT: one message until admin replies =====
REPORT_TEXT = ("📝 Send your query or screenshot below 📸\n\n"
               "⚠️ You can send only one message until the admin replies ⏳")
base_button, base_message, base_reply = on_button, on_message, group_reply


async def on_button(update, context):
    q = update.callback_query
    if q.data != "report":
        return await base_button(update, context)
    if str(q.from_user.id) in data.get("open", []):
        return await q.answer("⏳ Please wait for the admin's reply.", show_alert=True)
    await q.answer()
    context.user_data["waiting"] = "report"
    await context.bot.send_message(q.message.chat.id, REPORT_TEXT,
                                   reply_markup=keyboard([back()]))
    await remove(context.bot, q.message.chat.id, q.message.message_id)


async def on_message(update, context):
    m = update.message
    user = update.effective_user
    if context.user_data.get("waiting") != "report" or not (m.text or m.photo):
        return await base_message(update, context)
    head = f"Issue from {user.full_name} (@{user.username or 'no username'})\nID: {user.id}"
    if m.photo:
        await context.bot.send_photo(GROUP_ID, m.photo[-1].file_id,
                                     caption=f"{head}\n\n{m.caption or ''}"[:1024])
    else:
        await context.bot.send_message(GROUP_ID, f"{head}\n\n{m.text}"[:4000])
    context.user_data.pop("waiting")
    data.setdefault("open", []).append(str(user.id))
    save()
    await m.reply_text("✅ Sent to admin. Please wait for the reply ⏳",
                       reply_markup=keyboard([back()]))


async def group_reply(update, context):
    await base_reply(update, context)
    original = update.message.reply_to_message
    for line in (original.text or original.caption or "").splitlines():
        if line.startswith("ID: ") and line[4:] in data.get("open", []):
            data["open"].remove(line[4:])
            save()
          
web = Flask(__name__)

@web.route("/")
def home():
    return "Telegram Bot is Running!"

def run_web():
    web.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )

Thread(target=run_web, daemon=True).start()


if __name__ == "__main__":
    main()
