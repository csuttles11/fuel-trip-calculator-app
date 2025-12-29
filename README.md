# ⛽ OnlyFill

OnlyFill is a simple and visually clean Flask web application that calculates the estimated fuel cost for a trip based on distance, vehicle fuel efficiency, and gas price. The app features a modern UI with a looping video background and custom branding.

---

## 🚀 Features

* Fuel cost calculator using:

  * Trip distance (miles)
  * Vehicle MPG
  * Gas price per gallon
* Real-time calculation on form submit
* Flask + Jinja templating
* Responsive layout
* Background video and custom logo
* Clean, minimal user interface

---

## 🧠 How It Works

The total fuel cost is calculated using the formula:

```
(miles ÷ mpg) × price per gallon
```

The result is rounded to two decimal places and displayed instantly on the page.

---

## 🛠 Tech Stack

* **Python**
* **Flask**
* **HTML / Jinja2**
* **CSS**
* **Google Fonts**
* **HTML5 Video**

---

## 📁 Project Structure

```
OnlyFill/
│
├── app.py
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   ├── video.mp4
│   ├── onlyfill.png
│   └── OnlyLogo.ico
└── README.md
```

---
## Screenshots

![alt text](image.png)

![alt text](image-1.png)

---

## ▶️ Running the App Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/onlyfill.git
cd onlyfill
```

### 2. Install dependencies

```bash
pip install flask
```

### 3. Run the app

```bash
python app.py
```

### 4. Open in browser
```
http://127.0.0.1:5000
```
---

## Future Improvements

* Mobile optimization
* Input validation and error handling
* Dark/light mode toggle
* Deployment (Render, Railway, or Vercel)
* Saving calculation history

---
## Author
Built by **CJ Suttles**
---

## 📄 License

This project is open-source and available under the MIT License.
