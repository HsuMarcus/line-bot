"""
本地測試腳本 - 可以在部署前測試功能
不需要 LINE API，直接測試加減分和排行榜功能
"""

import json

DATA_FILE = 'test_data.json'

def load_data():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_point(name):
    data = load_data()
    if name not in data:
        data[name] = 0
    data[name] += 1
    save_data(data)
    return data[name]

def subtract_point(name):
    data = load_data()
    if name not in data:
        data[name] = 0
    data[name] = max(0, data[name] - 1)
    save_data(data)
    return data[name]

def get_ranking():
    data = load_data()
    if not data:
        return "目前還沒有記錄喔！"
    
    sorted_data = sorted(data.items(), key=lambda x: x[1], reverse=True)
    
    ranking_text = "🏆 不禮貌排行榜 🏆\n" + "="*25 + "\n"
    for idx, (name, count) in enumerate(sorted_data, 1):
        emoji = "👑" if idx == 1 else f"{idx}."
        ranking_text += f"{emoji} {name}: {count} 次\n"
    
    return ranking_text

def reset_data():
    save_data({})
    return "已清空所有記錄！"

def main():
    print("=== 有禮貌運動 Bot 測試工具 ===\n")
    
    while True:
        print("\n請輸入指令：")
        print("1. /加 名字")
        print("2. /減 名字")
        print("3. /排行")
        print("4. /重置")
        print("5. exit (結束)")
        
        command = input("\n> ").strip()
        
        if command == "exit":
            print("再見！")
            break
        
        if command.startswith('/加 '):
            name = command.split(' ', 1)[1]
            count = add_point(name)
            print(f"\n❌ {name} 又講髒話了！\n目前累計：{count} 次")
        
        elif command.startswith('/減 '):
            name = command.split(' ', 1)[1]
            count = subtract_point(name)
            print(f"\n✅ {name} 被扣掉一次\n目前剩下：{count} 次")
        
        elif command == '/排行':
            print(f"\n{get_ranking()}")
        
        elif command == '/重置':
            print(f"\n{reset_data()}")
        
        else:
            print("\n❌ 無效的指令，請重新輸入！")

if __name__ == "__main__":
    main()
