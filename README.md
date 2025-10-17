# Executive Dashboard

A modern, responsive executive dashboard built with Python Flask, HTML, and CSS.

## Project Structure

```
dashboard/
│
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
│
├── templates/             # HTML templates
│   └── index.html        # Main dashboard page
│
└── static/               # Static files
    ├── css/
    │   └── style.css    # Dashboard styles
    └── js/
        └── main.js      # Dashboard JavaScript
```

## Setup Instructions

1. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   python app.py
   ```

5. **Access the dashboard**:
   Open your browser and navigate to `http://localhost:5000`

## Features

- 📊 **Excel File Upload**: Upload `.xlsx` or `.xls` files directly
- 🤖 **Automatic Chart Generation**: Creates charts based on your data columns
- 📈 **Multiple Chart Types**: Bar, pie, and line charts automatically generated
- 🎯 **Dynamic Metrics**: Dashboard metrics update with your data
- 🗑️ **Chart Management**: Delete unwanted charts with one click
- 🔄 **Persistent Data**: Last uploaded data is saved and reloaded
- 🎨 **Modern UI**: Clean, responsive design
- 📱 **Mobile Friendly**: Works on all devices
- 🔀 **Multiple Dashboards**: Executive and Operational views
- 🎨 **Interactive Charts**: Hover for details, click to delete

## Customization

- **Styling**: Modify `static/css/style.css` to change colors, fonts, and layout
- **Data**: Update the `/api/data` endpoint in `app.py` to connect to your data source
- **Metrics**: Add or modify metric cards in `templates/index.html`
- **JavaScript**: Enhance functionality in `static/js/main.js`

## Current Status

The dashboard is currently in a **clean state** with no pre-configured charts or metrics. This allows you to build exactly what you need:

- ✅ Excel upload is working
- ✅ Data processing is functional
- ✅ Chart rendering library (Chart.js) is loaded
- ⏳ Charts and metrics will be added as specified

Upload your Excel file and then specify what charts and metrics you want to see!

## Next Steps

- Upload your hospital/health case Excel file
- Specify which metrics to display
- Choose which charts to create
- Customize as needed
- Add filtering and date range selection (future)

