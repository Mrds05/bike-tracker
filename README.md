# 🏍️ Bike Mileage Tracker

A Progressive Web App (PWA) to track your bike's fuel efficiency — log fill-ups, view mileage trends, and get monthly averages on a clean dashboard.

## ✨ Features

- **Log fill-ups** — Enter fuel filled (litres) + KM ridden on previous tank
- **Auto-calculate mileage** — km/L computed automatically
- **Dashboard with graphs** — Line chart (per fill-up) + Bar chart (monthly averages)
- **Calendar view** — See which days you filled up
- **History** — Full list with good/low mileage badges
- **Offline support** — Works without internet (Service Worker)
- **📱 Phone shortcut** — Install as a home screen app (PWA)

## 📲 Add to Home Screen (Phone Shortcut)

### Android (Chrome)
1. Open the app URL in Chrome
2. Tap the **⋮ menu → "Add to Home screen"**
3. Or tap the **Install** banner that appears automatically

### iPhone (Safari)
1. Open the URL in Safari
2. Tap **Share → "Add to Home Screen"**

## 🚀 Deploy to GitHub Pages (Free Hosting)

```bash
# 1. Create a GitHub repo (e.g. bike-tracker)
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/bike-tracker.git
git push -u origin main

# 2. Enable GitHub Pages
# Go to: Repo Settings → Pages → Source: main branch / root
# Your app URL: https://YOUR_USERNAME.github.io/bike-tracker/
```

## 📁 File Structure

```
bike-mileage-tracker/
├── index.html        ← Main app (HTML + CSS + JS, all-in-one)
├── manifest.json     ← PWA manifest (enables "Add to Home Screen")
├── sw.js             ← Service Worker (offline support)
├── icon-192.png      ← App icon (192×192)
├── icon-512.png      ← App icon (512×512)
└── README.md
```

## 💾 Data Storage

All data is stored locally in your browser using `localStorage`. No server, no account needed. Your data stays on your phone.

## 🛠️ How Mileage is Calculated

```
Mileage (km/L) = KM ridden on previous tank ÷ Litres filled now
```

When you fill a full tank, note the KM shown on your odometer since last full fill. That's the KM to enter.

---
Made with ❤️ — No backend, no accounts, just pure local-first tracking.
