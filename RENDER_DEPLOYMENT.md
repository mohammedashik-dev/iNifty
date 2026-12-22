# Deploy to Render.com

**Host your NIFTY50 Strategy Tester on Render!**

---

## 🚀 Two Options

### Option A: Web Dashboard Only (Simple)
- Runs web portal at render.com
- Shows backtest results
- No live trading
- **Cost:** FREE tier available

### Option B: Web + Paper Trading (Full)
- Web dashboard + paper trader
- Live trading simulation
- Discord alerts in real-time
- **Cost:** Paid tier needed

---

## 📋 Prerequisites

1. **GitHub Account** (already have it ✓)
2. **Render Account** (free signup at render.com)
3. **Environment variables ready**

---

## ✅ Option A: Deploy Web Dashboard Only

### Step 1: Connect GitHub to Render

1. Go to https://render.com
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Select your repository: `iNifty`
5. Choose branch: `main`

### Step 2: Configure Service

| Setting | Value |
|---------|-------|
| **Name** | `nifty-web-dashboard` |
| **Environment** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python web.py` |
| **Plan** | Free tier |

### Step 3: Add Environment Variables

```
ZERODHA_API_KEY=your_key
ZERODHA_API_SECRET=your_secret
ZERODHA_ACCESS_TOKEN=your_token
ZERODHA_USER_ID=your_user_id
DISCORD_WEBHOOK_URL=your_webhook
INITIAL_CAPITAL=100000
POSITION_SIZE=0.02
```

### Step 4: Deploy

Click "Create Web Service" → Done!

**Access at:** `https://nifty-web-dashboard.onrender.com`

---

## 🚀 Option B: Deploy Web + Paper Trading

### Step 1-2: Same as Option A

### Step 3: Create Second Service (Paper Trader)

1. Go to Render Dashboard
2. Click "New +" → "Background Worker"
3. Configure:

| Setting | Value |
|---------|-------|
| **Name** | `nifty-paper-trader` |
| **Environment** | `Python 3` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `python paper_trader.py` |
| **Plan** | Starter ($7/month) |

### Step 4: Add Environment Variables

Same as Option A

### Step 5: Deploy

Click "Create Background Worker"

**Result:**
- Web dashboard: `https://nifty-web-dashboard.onrender.com`
- Paper trader: Running continuously
- Discord alerts: Sent to your webhook

---

## 🔧 Start Commands

### Web Dashboard
```bash
python web.py
```
Access at: `http://localhost:5000`

### Paper Trading
```bash
python paper_trader.py
```
Runs in background, sends Discord alerts

### CLI (Local Only)
```bash
python cli.py
```

---

## 📝 Deployment File Options

### Option 1: Using Procfile (Simpler)

Already included: `Procfile`

```
web: python web.py
worker: python paper_trader.py
```

**How to use:**
1. Push to GitHub
2. Render auto-detects Procfile
3. Auto-deploys both services

### Option 2: Using render.yaml (Advanced)

Already included: `render.yaml`

Defines full configuration including:
- Service types
- Build commands
- Environment variables
- Database (optional)

---

## 🌐 Free vs Paid Tiers

| Feature | Free | Starter |
|---------|------|---------|
| **Web Services** | ✓ | ✓ |
| **Background Workers** | ✗ | ✓ |
| **Cost** | $0 | $7/month |
| **Auto-sleep** | Yes (30 min) | No |
| **Always Running** | No | Yes |

**Recommendation:**
- **Just web portal:** Free tier
- **Paper trading 24/7:** Starter tier

---

## 🔐 Secure Your Credentials

**NEVER commit .env to GitHub!**

✅ Already protected with `.gitignore`

**On Render:**
1. Add variables in Dashboard
2. Render encrypts them
3. Never shown in logs
4. Safe!

---

## 📊 Expected Deployment Time

| Step | Time |
|------|------|
| Connect GitHub | 2 min |
| Configure service | 3 min |
| Add variables | 2 min |
| Deploy | 3-5 min |
| **Total** | **10-15 min** |

---

## ✅ Verify Deployment

### Web Dashboard
1. Visit: `https://nifty-web-dashboard.onrender.com`
2. Should load dashboard
3. Can run backtests

### Paper Trader
1. Check Render logs
2. Should show: "Market closed. Waiting for open..."
3. During market hours: Shows price updates

---

## 🚨 Common Issues

### "ModuleNotFoundError: No module named 'flask'"
- Render didn't install requirements
- **Fix:** Check `requirements.txt` has `flask`
- Push to GitHub again

### "Zerodha connection failed"
- Access token expired
- **Fix:** Get fresh token with `python auto_auth.py`
- Update in Render environment

### "Paper trader not running"
- Using free tier (services auto-sleep)
- **Fix:** Upgrade to Starter ($7/month)
- Or manually trigger from web UI

### "Discord webhook not working"
- URL incorrect
- **Fix:** Verify webhook URL in environment
- Test manually: `curl <webhook_url>`

---

## 📈 What Runs on Render

### Web Service (Always Available)
```
http://nifty-web-dashboard.onrender.com
- Dashboard
- Backtest runner
- Results viewer
```

### Background Worker (Starter+ Only)
```
Runs continuously
- Fetches NIFTY50 data
- Builds 5-min candles
- Runs strategies
- Sends Discord alerts
```

---

## 💡 Cost Breakdown

| Service | Plan | Cost/Month |
|---------|------|-----------|
| Web Dashboard | Free | $0 |
| Paper Trader | Starter | $7 |
| **Total** | | **$7** |

---

## 🎯 Recommended Setup

### For Testing/Learning:
```
Deploy on FREE tier
- Web dashboard only
- Run paper_trader.py locally
- Low cost, good for testing
```

### For 24/7 Monitoring:
```
Deploy BOTH on Starter
- Web dashboard on Render
- Paper trader on Render
- Continuous monitoring
- $7/month cost
```

### For Production:
```
Consider upgrading plan
- More resources
- Better uptime
- Scale as needed
```

---

## 🚀 Deploy Now!

### Quick Deploy Steps:

1. **Go to Render:** https://render.com

2. **Click "New +"** → "Web Service"

3. **Connect GitHub** → Select `iNifty` repo

4. **Configure:**
   ```
   Name: nifty-web-dashboard
   Build: pip install -r requirements.txt
   Start: python web.py
   ```

5. **Add Environment Variables**

6. **Click Deploy**

7. **Wait 5 minutes**

8. **Visit:** `https://nifty-web-dashboard.onrender.com`

---

## 📞 Render Support

- Docs: https://render.com/docs
- Status: https://render.com/status
- Dashboard: https://dashboard.render.com

---

## 🎉 You're Deployed!

Your NIFTY50 Strategy Tester is now on the internet!

**Share link:** `https://nifty-web-dashboard.onrender.com`

Happy trading! 📈
