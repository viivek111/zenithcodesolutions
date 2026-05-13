# ZenithCode Solutions – Business Website

A fully animated, production-grade business website built with Python (Flask) + HTML/CSS/JS.

## 🚀 Quick Start

### 1. Install Python Dependencies
```bash
pip install flask
```

### 2. Run the Website
```bash
python app.py
```

### 3. Open in Browser
Visit: http://localhost:5000

---

## 📁 Project Structure
```
zenithcode/
├── app.py              ← Python Flask server (main entry point)
├── requirements.txt    ← Python dependencies
├── templates/
│   └── index.html      ← Full website with all animations
└── README.md
```

## ✨ Features

- **Fully Animated** – Custom cursor, scroll reveals, floating orbs, counter animations, parallax
- **Best Performance** – Minimal JS, CSS animations (GPU-accelerated), lazy loading
- **Best UI/UX** – Dark navy theme, Syne + DM Sans typography, card hover effects
- **Contact Form** – Connects to Flask `/api/contact` endpoint
- **Responsive** – Works on mobile, tablet, and desktop
- **ZenithCode Logo** – SVG fingerprint-style logo matching your business card

## 🎨 Design Details

- **Colors**: Deep Navy (#1a3558) + Electric Blue (#4f9cf9) + Warm Gold (#e8c87a)
- **Fonts**: Syne (headings, bold) + DM Sans (body, clean)
- **Animations**: Scroll reveal, floating orbs, count-up stats, progress bar, cursor trail
- **Sections**: Hero → Services → About → Process → Portfolio → Tech Stack → Testimonials → Contact → Footer

## 📬 Contact Form

The form sends POST requests to `/api/contact`. 
To enable real email sending, add SMTP credentials to `app.py`.

## 🌐 Deployment

For production, use:
```bash
pip install gunicorn
gunicorn app:app
```
