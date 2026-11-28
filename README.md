# Autonomous Traffic Signal Control

A machine-learning-based traffic signal control system using SUMO simulation and real-time traffic metrics to predict signal priority and dynamically adjust green-light durations.

## Tech Stack

- **Language:** Python
- **Backend:** Django
- **Machine Learning:** Scikit-learn, Random Forest
- **Simulation:** SUMO, TraCI
- **Data Processing:** Pandas
- **Frontend:** HTML, CSS, JavaScript

## Key Features

- Random Forest-based NS/EW signal prediction.
- Adaptive green-light duration based on vehicle count, queue length, and waiting time.
- Waiting-time-based fairness override.
- Minimum and maximum green-time constraints.
- Safe yellow-light transitions.
- Real-time traffic monitoring through a Django dashboard.
- SUMO simulation control through the dashboard.

## Project Structure

```text
├── agent/                  # Traffic signal decision controller
├── config/                 # Django project configuration
├── dataset+documentation/  # Dataset and documentation
├── ml/                     # Dataset, training and prediction
├── simulation/             # SUMO network and simulation
├── traffic/                # Django dashboard and simulation management
├── manage.py
└── README.md
```

## Setup & Execution

1. Install Python and SUMO.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the Django server:

   ```bash
   python manage.py runserver
   ```

4. Open `http://127.0.0.1:8000/` and start the simulation from the dashboard.

