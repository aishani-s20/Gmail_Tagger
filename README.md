# 📧 Gmail Vibe Filter

> Automatically classify and tag your Gmail emails with AI-powered sentiment analysis

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Chrome Extension](https://img.shields.io/badge/Chrome-Extension-green.svg)

**Gmail Vibe Filter** is a Chrome extension that uses NLP to automatically categorize your emails with colorful badges. Never miss important deadlines, job opportunities, or events again!

## ✨ Features

- 🎯 **Smart Classification** - Automatically detects email categories
- 🎨 **Color-Coded Badges** - Visual tags for quick identification
- ⚡ **Real-Time Analysis** - Works as you browse Gmail
- 🔒 **Privacy First** - Only subject lines are analyzed
- 🆓 **Free to Use** - No installation or setup required

## 🏷️ Email Categories

| Badge | Color | Examples |
|-------|-------|----------|
| 📌 REMINDER | Orange | Deadlines, forms, action required, attendance |
| 💼 JOBS | Dark Blue | Internships, hiring, job openings, careers |
| 🎉 EVENT | Bright Blue | Workshops, hackathons, meetups, seminars |
| 💚 WHOLESOME | Green | Positive, uplifting messages |
| 👋 FRIENDLY | Purple | Networking, connections, follow requests |
| 😬 PASSIVE-AGGRESSIVE | Red | Urgent warnings, missed deadlines |
| 📰 NEUTRAL | Gray | Newsletters, promotions, updates |

## 🚀 Installation

### Step 1: Download the Extension

1. Click the green **Code** button above
2. Select **Download ZIP**
3. Extract the ZIP file to a folder on your computer

### Step 2: Load Extension in Chrome

1. Open Google Chrome
2. Go to `chrome://extensions/` (or click the three dots → More tools → Extensions)
3. Enable **Developer mode** by toggling the switch in the top-right corner
4. Click the **Load unpacked** button
5. Select the folder you extracted in Step 1
6. The extension should now appear in your extensions list ✅

### Step 3: Use in Gmail

1. Open [Gmail](https://mail.google.com)
2. Refresh the page if already open
3. You'll see colorful badges next to your email subjects! 🎉

That's it! The extension is now active and working.

## 🎨 How It Looks

The extension adds small, colorful badges next to each email subject line in your Gmail inbox:

```
📧 "Reminder: Submit assignment by Friday" [REMINDER 🟠]
📧 "Job Opening: Software Engineer Position" [JOBS 🔵]
📧 "Workshop: Introduction to AI - Tomorrow" [EVENT 🔵]
```

## 🛠️ Usage Tips

- **Automatic** - No configuration needed, just browse Gmail normally
- **Real-time** - Badges appear as you scroll and load new emails
- **Works everywhere** - Inbox, sent, drafts, and all folders
- **Always on** - Runs automatically when you visit Gmail

## 🐛 Troubleshooting

### Extension not loading
- ✅ Make sure **Developer mode** is enabled in `chrome://extensions/`
- ✅ Check that you selected the correct folder when loading
- ✅ Look for any error messages in the extensions page

### No badges appearing
- ✅ Refresh Gmail page (F5 or Ctrl+R)
- ✅ Check that the extension is enabled in `chrome://extensions/`
- ✅ Open browser console (F12) and look for any error messages
- ✅ Make sure you're on `mail.google.com`

### Badges disappeared after closing Chrome
- ✅ This is normal - just refresh Gmail and they'll reappear
- ✅ The extension needs to be enabled in `chrome://extensions/`

### Still having issues?
Open an [issue on GitHub](https://github.com/YOUR-USERNAME/gmail-vibe-filter/issues) and describe the problem.

## 🔒 Privacy & Security

- ✅ Only email **subject lines** are analyzed (not full email content)
- ✅ No data is stored or logged
- ✅ Analysis happens on a secure backend server
- ✅ No personal information is collected
- ✅ No tracking or analytics

## 📜 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Backend framework
- [NLTK VADER](https://github.com/cjhutto/vaderSentiment) - Sentiment analysis
