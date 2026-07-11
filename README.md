<p align="center">
  <div style="font-size: 72px; text-align: center;">🥗</div>
</p>

<h1 align="center">NutriPlan AI</h1>

<p align="center">
  <strong>A premium, culturally-aware Indian diet planner with a modern glassmorphism interface, powered by smart algorithms and nutritionist oversight.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blueviolet?style=flat-square" />
  <img src="https://img.shields.io/badge/flask-3.0-000000?style=flat-square&logo=flask" />
  <img src="https://img.shields.io/badge/python-3.10+-3776ab?style=flat-square&logo=python" />
  <img src="https://img.shields.io/badge/tailwind-3-38bdf8?style=flat-square&logo=tailwindcss" />
  <img src="https://img.shields.io/badge/jinja2-3.1-b41717?style=flat-square&logo=jinja" />
</p>

---

## ✨ Overview

**NutriPlan AI** is a full-stack personalized diet and nutrition planning application tailored for the Indian demographic. It combines a dynamic **Flask** backend with a visually stunning, responsive **Tailwind CSS** frontend. The platform intelligently generates tailored meal plans while routing complex medical conditions to certified nutritionists for manual review.

The interface is designed with a premium, modern aesthetic—featuring frosted glassmorphism, fluid animations, and a soothing health-focused color palette.

### Key Highlights

- 🧠 **Smart Generation** — Automatically calculates macros, target calories, and dynamic grocery costs based on BMI, budget, and goals.
- 🩺 **Medical Gating** — Automatically flags plans for users with conditions (e.g., Diabetes, PCOS, Thyroid) for mandatory Nutritionist approval.
- 🥘 **Culturally Aware** — Generates hyper-localized Indian diets categorized by regional cuisines (North, South, East, West).
- 📊 **Nutritionist Dashboard** — A dedicated bento-style workspace for nutritionists to review, approve, and add notes to flagged plans.
- 🎨 **Spatial UI** — Premium glassmorphism, animated gradient progress bars, dynamic health tags, and buttery-smooth hover states.
- 🗄️ **Lightweight DB** — Local JSON-based storage engine for easy portability and rapid prototyping.

---

## 🏗️ Architecture

NutriPlan AI utilizes a clean MVC (Model-View-Controller) architecture, decoupling the routing layer from the core algorithmic logic and storage system.

```text
┌──────────────────────────────────────────────────────┐
│                    Frontend (UI)                      │
│  ┌────────┐ ┌──────────┐ ┌─────────┐ ┌───────────┐  │
│  │ Forms  │ │Dashboard │ │Plan View│ │ Checkout  │  │
│  └────────┘ └──────────┘ └─────────┘ └───────────┘  │
│         Tailwind CSS · Glassmorphism · Jinja2         │
└────────────────────┬─────────────────────────────────┘
                     │  HTTP GET / POST
┌────────────────────▼─────────────────────────────────┐
│               Flask Routing Layer (app.py)            │
│  /generate ──────► Process Form & Call Algorithm     │
│  /dashboard ─────► Fetch Pending Plans for Review    │
│  /plan/<id> ─────► Render Generated Plan             │
└────────────────────┬─────────────────────────────────┘
                     │
┌────────────────────▼─────────────────────────────────┐
│               Core Logic & Storage (utils.py)         │
│  ┌─────────────────┐  ┌──────────────────────────┐   │
│  │ Plan Generator  │  │ JSON Storage Engine      │   │
│  │ (Macros, Cost)  │  │ (data.json)              │   │
│  └────────┬────────┘  └──────────┬───────────────┘   │
│           │ Medical Flags        │ CRUD Operations   │
│  ┌────────▼────────┐  ┌──────────▼───────────────┐   │
│  │ Nutritionist    │  │ File System              │   │
│  │ Review Gating   │  │                          │   │
│  └─────────────────┘  └──────────────────────────┘   │
└──────────────────────────────────────────────────────┘
```

### Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | HTML5 · Jinja2 Templating |
| **Styling** | Tailwind CSS (via CDN) · Glassmorphism |
| **Typography** | Outfit (Google Fonts) |
| **Backend** | Python · Flask |
| **Database** | JSON File-based Storage (`data.json`) |
| **Testing** | Pytest · Custom Verification Scripts |

---

## 📁 Project Structure

```text
DietPlan/
├── app.py                     # Flask application routes and controllers
├── utils.py                   # Core business logic, algorithms, and DB ops
├── data.json                  # Lightweight JSON database store
│
├── verify.py                  # Integration testing for standard flows
├── verify_notifications.py    # Test suite for notification systems
├── verify_pricing.py          # Test suite for subscription logic
├── test_app.py                # Endpoint and integration tests
│
└── templates/                 # Jinja2 HTML Templates
    ├── base.html              # Root layout: Outfit font, CSS design system
    ├── index.html             # Landing page & diet generation form
    ├── dashboard.html         # Nutritionist workspace and bento grid
    ├── plan.html              # Detailed meal plan visualization
    ├── payment.html           # Mockup secure checkout page
    ├── login*.html            # Authentication flows (User/Nutritionist)
    └── ...
```

---

## 🚀 Features

### 🥗 Diet Generation Engine

| Feature | Description |
|---|---|
| **Macro Calculation** | Calculates specific Carb (50%), Protein (30%), and Fat (20%) targets in grams based on computed BMI and health goals. |
| **Regional Cuisine Mapping** | Tailors breakfast, lunch, and dinner options dynamically based on geographic preferences (North vs South Indian). |
| **Budget Awareness** | Automatically estimates daily grocery costs within the user's defined budget bounds. |
| **Medical Flagging** | Detects conditions like PCOS or Diabetes and locks the 30-day journey at Day 0 until a Nutritionist verifies the plan. |

### 👨‍⚕️ Nutritionist Dashboard

A dedicated workspace for professionals to monitor and manage user health plans:

| Feature | Description |
|---|---|
| **Live Search** | Client-side JavaScript filtering by Patient Name or PID. |
| **Quick Menu Access** | See a summarized view of the patient's breakfast, lunch, and dinner at a glance. |
| **Progress Tracking** | Monitor how many days the patient has completed in their subscription plan. |
| **Approval Workflow** | Add professional notes and instantly approve pending plans, updating the patient's status. |

### 📈 Patient Plan View

- **Daily Water Tracker**: Interactive glasses to track 8 cups of water.
- **Smart Grocery List**: Extracted grocery items with estimated calorie impacts.
- **Journey Progress**: Animated gradient progress bar mapping the current day against the total subscription duration (30, 90, or 180 days).
- **Meal Completion**: Gamified meal tracking (✅ Completed / ❌ Skipped) with feedback forms for skipped meals.

---

## 🎨 Design System

### Color Palette

| Role | Color | Hex | Usage |
|---|---|---|---|
| **Background** | Mint Green | `#f0fdf4` | Page background gradient start |
| **Foreground** | Dark Gray | `#1f2937` | Primary text |
| **Primary** | Emerald | `#22c55e` | Primary accent, buttons, glows, gradients |
| **Secondary** | Blue | `#2563eb` | Gradient pairings, info tags |
| **Accent** | Red | `#ef4444` | Medical flags, incomplete actions |
| **Warm** | Yellow | `#eab308` | Pending review status, fat macros |

### Glassmorphism Recipe

```css
.glass-card {
    background: rgba(255, 255, 255, 0.8);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.3);
    box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.07);
    border-radius: 24px;
}
```

### Special Effects

| Effect | Implementation |
|---|---|
| **Gradient Text** | `linear-gradient(to right, #16a34a, #2563eb)` with `-webkit-background-clip: text` |
| **Entrance Animations** | Custom `@keyframes fadeInUp` for smooth page loads |
| **Hover Scale** | `transform: scale(1.02)` on cards for a tactile, responsive feel |
| **Progress Bars** | `bg-gradient-to-r from-green-500 to-emerald-500` with transition durations |

---

## 🔧 Installation & Development

### Prerequisites

| Tool | Version | Purpose |
|---|---|---|
| [Python](https://www.python.org/) | 3.10+ | Backend runtime |
| [pip](https://pip.pypa.io/en/stable/) | Latest | Package manager |

### 1. Clone & Setup

```bash
git clone https://github.com/hardikgupta517/DietPlan.git
cd DietPlan

# Create a virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate       # Windows
# source venv/bin/activate  # macOS/Linux

# Install dependencies (Flask & Pytest)
pip install flask pytest
```

### 2. Run the Application

```bash
python app.py
# → Flask server running on http://127.0.0.1:5000
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser to interact with the application.

### 3. Run Tests

To verify the core logic and endpoints, run the included test suite:

```bash
# Run endpoint tests
python test_app.py

# Run business logic verification scripts
python verify.py
python verify_notifications.py
python verify_pricing.py
```

---

<p align="center">
  <strong>Built with 💚 for healthy living</strong><br/>
  <em>Personalized nutrition. Accessible to everyone.</em>
</p>
