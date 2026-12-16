# 🌦️ Weather Application

A simple Python command-line application that retrieves real-time weather information for a city using public APIs.

## 📌 Overview

This project was built to practise working with external APIs and retrieving real-world data using Python.

The application allows users to enter a city name, retrieves its geographical coordinates, and uses those coordinates to fetch weather information.

## ⚙️ How It Works

The application uses two Open-Meteo APIs:

1. **Geocoding API:** Searches for a city and retrieves its geographical information, including latitude and longitude.
2. **Weather API:** Uses the retrieved coordinates to obtain weather conditions for the selected location.

The application then processes the JSON response and displays the relevant weather information in the terminal.

## 🛠️ Technologies Used

- Python
- Requests library
- Open-Meteo Geocoding API
- Open-Meteo Weather API
- JSON

## 🚀 Features

- Accepts user input for city searches.
- Retrieves geographical coordinates through the Geocoding API.
- Fetches weather information using latitude and longitude.
- Processes JSON responses from external APIs.
- Handles HTTP requests and potential errors.

## 📦 Requirements

- Python 3.x
- Requests library
- Internet connection

## 🔧 Installation and Usage

**1. Clone the repository**

```bash
git clone [(https://github.com/jeffbraka-arch/simple-weather-app)
```

**2. Navigate into the project directory**

```bash
cd weather-application
```

**3. Install the required library**

```bash
pip install requests
```

**4. Run the application**

```bash
python main.py
```

**5. Enter a city name when prompted.**

## 🌐 APIs Used

- [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api)
- [Open-Meteo Weather API](https://open-meteo.com/en/docs)

## 📚 What I Learned

Through this project, I practised:

- Making HTTP GET requests using Python's Requests library.
- Working with API endpoints and query parameters.
- Understanding HTTP responses and status codes.
- Retrieving and processing JSON data.
- Accessing nested dictionaries and lists.
- Handling exceptions when working with external services.
- Understanding how multiple APIs can work together to achieve a common goal.

## 🔮 Future Improvements

- Display additional weather information.
- Improve the terminal interface.
- Allow users to retrieve weather information for multiple locations.
- Introduce a graphical user interface.

---

**Author:** [Jeffbraka - arch]

*This project is part of my journey towards becoming a better Python developer through practical projects and working with real-world data.*
