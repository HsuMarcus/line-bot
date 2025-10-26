from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage
import os
import json
from datetime import datetime

app = Flask(__name__)

# LINE Bot 設定（稍後要填入你的）
LINE_CHANNEL_ACCESS_TOKEN = os.environ.get('LINE_CHANNEL_ACCESS_TOKEN', 'YOUR_CHANNEL_ACCESS_TOKEN')
LINE_CHANNEL_SECRET = os.environ.get('LINE_CHANNEL_SECRET', 'YOUR_CHANNEL_SECRET')

line_bot_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(LINE_CHANNEL_SECRET)

# 資料檔案
DATA_FILE = 'politeness_data.json'

def load_data():
    """載入資料"""
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data(data):
    """儲存資料"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_point(user_name):
    """增加髒話次數"""
    data = load_data()
    if user_name not in data:
        data[user_name] = 0
    data[user_name] += 1
    save_data(data)
    return data[user_name]

def subtract_point(user_name):
    """減少髒話次數"""
    data = load_data()
    if user_name not in data:
        data[user_name] = 0
    data[user_name] = max(0, data[user_name] - 1)  # 不會變成負數
    save_data(data)
    return data[user_name]

def get_ranking():
    """取得排行榜"""
    data = load_data()
    if not data:
        return "目前還沒有記錄喔！"
    
    # 排序（次數多的排前面）
    sorted_data = sorted(data.items(), key=lambda x: x[1], reverse=True)
    
    ranking_text = "🏆 不禮貌排行榜 🏆\n" + "="*25 + "\n"
    for idx, (name, count) in enumerate(sorted_data, 1):
        emoji = "👑" if idx == 1 else f"{idx}."
        ranking_text += f"{emoji} {name}: {count} 次\n"
    
    return ranking_text

def reset_data():
    """重置所有資料"""
    save_data({})
    return "已清空所有記錄！"

@app.route("/callback", methods=['POST'])
def callback():
    """LINE Bot webhook 接收訊息"""
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)
    
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    
    return 'OK'

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    """處理訊息"""
    text = event.message.text.strip()
    reply_text = ""
    
    # 指令處理
    if text.startswith('/加 ') or text.startswith('/add '):
        # 格式：/加 名字
        name = text.split(' ', 1)[1] if len(text.split(' ', 1)) > 1 else ""
        if name:
            count = add_point(name)
            reply_text = f"❌ {name} 又講髒話了！\n目前累計：{count} 次"
        else:
            reply_text = "請輸入名字喔！\n範例：/加 小明"
    
    elif text.startswith('/減 ') or text.startswith('/subtract '):
        # 格式：/減 名字
        name = text.split(' ', 1)[1] if len(text.split(' ', 1)) > 1 else ""
        if name:
            count = subtract_point(name)
            reply_text = f"✅ {name} 被扣掉一次\n目前剩下：{count} 次"
        else:
            reply_text = "請輸入名字喔！\n範例：/減 小明"
    
    elif text in ['/排行', '/rank', '/ranking', '/排名']:
        reply_text = get_ranking()
    
    elif text in ['/重置', '/reset', '/清空']:
        reply_text = reset_data()
    
    elif text in ['/help', '/說明', '/指令']:
        reply_text = """📖 有禮貌運動 Bot 使用說明
        
📝 指令列表：
/加 名字 - 記錄某人講髒話
/減 名字 - 扣掉一次記錄
/排行 - 查看不禮貌排行榜
/重置 - 清空所有記錄
/說明 - 顯示此說明

範例：
/加 小明
/減 小華
/排行"""
    
    else:
        # 如果不是指令，不回應（避免干擾對話）
        return
    
    # 回覆訊息
    if reply_text:
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text=reply_text)
        )

@app.route("/")
def home():
    return "LINE Bot is running! 🤖"

if __name__ == "__main__":
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
