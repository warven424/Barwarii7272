import re
from telethon import TelegramClient, events
from telethon.sessions import StringSession

# ========== ڕێکخستنەکان ==========
api_id = 33774652
api_hash = "c438941d8f43a0ff59fcc4b3f3c2fb42"
session = "1AZWarzgBu0095-8_f2mmYoPA2lyzp9Ci6S3XhdrOYrUSjPjB0rR4jWMJ821uOMtkMROLVdFZCc5Rt7t6bw23iFzepIU8gqg3utYebXMc6HcJIIfWeDgew9M-k3PRjArtbo-NRigRM5yUYkI0QdVDnO9Pe73DCC3crAeHRK7Q1eAERu2Ac8cN4o5cwOwf89zJZnyPRFd0Zo9Vj9YfYfN7IctODZfH8OFBew5L0jvi2ymXfLQthq6oq-83o1r95QTBt1lrzCDBskwZdxBv_p1U5nyQ_OR1PUq3Z1p2novE1zBVHk0YEm98kP1ZxI3pqeQ4r08v9dIX1gZ91F4Mz3kCmRrRWrjH9V0="

SOURCE_CHANNEL = "@WarnisxCcScrap"
TARGET_CHANNEL = "@Cc428Card"
# ===================================

def format_card_data(text):
    # گەڕان بۆ کارت (ڕێگەدان بە بۆشایی لە دەوری |)
    cc_match = re.search(r'(\d{16})\s*\|\s*(\d{2})\s*\|\s*(\d{4})\s*\|\s*(\d{3,4})', text)
    if cc_match:
        cc, month, year, cvv = cc_match.groups()
        bin_num = cc[:6]
    else:
        # ئەگەر کارت نەدۆزرایەوە، هەمان دەق بگەڕێنەوە (کە ناوەکانی تێدا گۆڕدراون)
        return text

    # دەرهێنانی Bank, Country, Type
    bank_match = re.search(r'Bank:\s*(.+)', text, re.IGNORECASE)
    country_match = re.search(r'Country:\s*(.+)', text, re.IGNORECASE)
    type_match = re.search(r'Type:\s*(.+)', text, re.IGNORECASE)

    bank = bank_match.group(1).strip() if bank_match else "N/A"
    country = country_match.group(1).strip() if country_match else "N/A"
    card_type = type_match.group(1).strip() if type_match else "N/A"

    # فۆرماتی خوازراو (تەنها ناوی @warven_24 لە سەرەوە و کۆتاییدا)
    formatted = f"""KURD Scrapper by @warven_24

CC: `{cc}|{month}|{year}|{cvv}`
BIN: `{bin_num}`
Bank: {bank}
Country: {country}
Type: {card_type}

Developed By @warven_24"""

    # ئەگەر کات لە کۆتاییدا هەبوو، زیادیشی بکە
    extra_match = re.search(r'(\d+\s+\d+:\d+\s+[AP]M)$', text)
    if extra_match:
        formatted += f"\n\n{extra_match.group(1)}"
    
    return formatted

client = TelegramClient(StringSession(session), api_id, api_hash)

@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):
    msg = event.message
    original_text = msg.text or ""

    # پشتگوێخستنی وێنە
    if msg.media:
        return
    
    # پشتگوێخستنی لینک
    url_pattern = r'https?://[^\s]+|www\.[^\s]+|t\.me/[^\s]+|telegram\.me/[^\s]+'
    if re.search(url_pattern, original_text):
        return

    # ========== گۆڕینی هەموو ناوە ناخوازراوەکان بۆ @warven_24 ==========
    original_text = original_text.replace("@About_Warnix", "@warven_24")
    original_text = original_text.replace("@Warrixx", "@warven_24")
    original_text = original_text.replace("@Warnisx", "@warven_24")
    original_text = original_text.replace("@About_Warnisx", "@warven_24")
    # =================================================================

    new_text = format_card_data(original_text)
    await client.send_message(TARGET_CHANNEL, new_text)

print("Bot is running... (هەموو ناوە ناخوازراوەکان گۆڕدراون بۆ @warven_24)")
client.start()
client.run_until_disconnected()
