# AI-Enhanced Traffic Management System for Smart Cities

A simple Flask-based web app demonstrating an AI-inspired traffic management interface for smart cities. Users can enter traffic-related metrics and receive a mock traffic congestion prediction.

## Features

- Flask web application with a friendly HTML front-end
- Input form for traffic features like traffic volume, average speed, vehicle count, time of day, weather, and road type
- Mock prediction logic to classify traffic state as:
  - High Congestion Expected
  - Moderate Traffic
  - Clear (Light Traffic)
- Responsive page styling with `static/style.css`

## Files

- `app.py` - Flask application entry point
- `templates/index.html` - Front-end form template
- `static/style.css` - CSS styling for the app

## Requirements

- Python 3.8+ recommended
- Flask

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install Flask:

```bash
pip install flask
```

## Run the app

```bash
python app.py
```

Then open `http://127.0.0.1:8000` in your browser.

## Notes

- The prediction logic is a simple mock for demonstration purposes and does not represent a real AI model.
- To extend this app, replace the mock logic with a trained model or integrate real traffic data streams.
