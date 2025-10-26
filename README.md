# 🤐 有禮貌運動 LINE Bot

記錄誰講髒話次數的 LINE Bot！完全免費部署。

## 📋 功能

- ✅ `/加 名字` - 記錄某人講髒話（+1）
- ✅ `/減 名字` - 扣掉一次記錄（-1）
- ✅ `/排行` - 查看不禮貌排行榜
- ✅ `/重置` - 清空所有記錄
- ✅ `/說明` - 顯示使用說明

## 🚀 部署步驟（完全免費！）

### 步驟 1：建立 LINE Bot

1. 前往 [LINE Developers Console](https://developers.line.biz/console/)
2. 登入你的 LINE 帳號
3. 點選「Create a new provider」（建立提供者）
   - 輸入任意名稱，例如：「MyBot」
4. 點選「Create a Messaging API channel」
5. 填寫資料：
   - **Channel name**（頻道名稱）：有禮貌運動 Bot
   - **Channel description**（頻道描述）：記錄髒話次數
   - **Category**（類別）：隨便選一個
   - **Subcategory**（子類別）：隨便選一個
   - 勾選同意條款
6. 點選「Create」

### 步驟 2：取得金鑰

在 LINE Developers Console 中：

1. 進入你剛建立的 Channel
2. 找到「Messaging API」頁籤
3. 記下這兩個重要資訊：
   - **Channel Secret**（在 Basic settings 頁面）
   - **Channel Access Token**（在 Messaging API 頁面，點選 Issue 來產生）

### 步驟 3：部署到 Render（免費）

1. 先把所有檔案上傳到 GitHub：
   - 註冊 [GitHub](https://github.com) 帳號（如果還沒有）
   - 建立一個新的 Repository
   - 把這些檔案都上傳：
     - `main.py`
     - `requirements.txt`
     - `render.yaml`
     - `README.md`

2. 前往 [Render](https://render.com)
   - 用 GitHub 帳號註冊/登入
   
3. 點選「New +」→「Web Service」

4. 連接你的 GitHub Repository

5. 設定：
   - **Name**：隨便取，例如 `politeness-bot`
   - **Region**：選 Singapore（比較近台灣）
   - **Branch**：main
   - **Build Command**：`pip install -r requirements.txt`
   - **Start Command**：`gunicorn main:app`
   - **Instance Type**：選「Free」

6. 新增環境變數（Environment Variables）：
   - 點選「Advanced」
   - 新增兩個環境變數：
     - Key: `LINE_CHANNEL_ACCESS_TOKEN`，Value: 貼上你的 Channel Access Token
     - Key: `LINE_CHANNEL_SECRET`，Value: 貼上你的 Channel Secret

7. 點選「Create Web Service」

8. 等待部署完成（約 3-5 分鐘）

9. 複製你的服務網址（類似 `https://your-app.onrender.com`）

### 步驟 4：設定 Webhook

回到 LINE Developers Console：

1. 進入你的 Channel
2. 在「Messaging API」頁籤找到「Webhook URL」
3. 輸入：`https://your-app.onrender.com/callback`（記得改成你的網址）
4. 點選「Update」
5. 點選「Verify」確認連接成功
6. 把「Use webhook」打開（enabled）
7. 把「Auto-reply messages」關閉（disabled）
8. 把「Greeting messages」關閉（disabled）

### 步驟 5：加 Bot 為好友

1. 在 LINE Developers Console 找到你的 Bot 的 QR Code
2. 用 LINE 掃描加入好友
3. 或者直接搜尋 Bot 的 ID

## 💬 使用範例

```
/加 小明
→ ❌ 小明 又講髒話了！目前累計：1 次

/加 小華
→ ❌ 小華 又講髒話了！目前累計：1 次

/加 小明
→ ❌ 小明 又講髒話了！目前累計：2 次

/排行
→ 🏆 不禮貌排行榜 🏆
  👑 小明: 2 次
  2. 小華: 1 次

/減 小明
→ ✅ 小明 被扣掉一次，目前剩下：1 次
```

## ⚠️ 注意事項

- **Render 免費版限制**：閒置 15 分鐘會休眠，第一次回應會慢 30-50 秒
- **LINE 免費額度**：每月 500 則訊息（一般群組綽綽有餘）
- **資料儲存**：資料存在 Render 的暫存空間，重啟服務會清空（如需永久儲存，可改用資料庫）

## 🔧 進階：使用資料庫（可選）

如果想要資料永久保存，可以使用免費的 MongoDB Atlas：

1. 註冊 [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. 建立免費的 M0 叢集
3. 修改 `main.py` 改用 MongoDB（需要 pymongo 套件）

## 🆘 常見問題

**Q: Bot 沒有回應？**
- 檢查 Webhook URL 是否正確
- 確認 Render 服務是否正常運作
- 檢查環境變數是否設定正確

**Q: 第一次回應很慢？**
- 這是 Render 免費版的限制，休眠後需要時間啟動

**Q: 資料會不見嗎？**
- Render 免費版重啟後資料會清空
- 如需永久保存，請使用資料庫

**Q: 可以加到群組嗎？**
- 可以！但要注意 LINE 免費額度（每月 500 則訊息）

## 📝 授權

MIT License - 隨意使用和修改！

---

有問題歡迎詢問！🎉
