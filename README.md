# Hotel Management System - Flask Application

A complete hotel billing and management system built with Flask, HTML, CSS, and Bootstrap.

## Features

- **Customer Management**: Enter and store guest information
- **Room Rent Calculator**: 4 room types with automatic billing
- **Restaurant Module**: Food ordering with menu and quantity selection
- **Laundry Service**: Laundry billing system
- **Game Center**: Gaming and entertainment billing
- **Complete Invoice**: Detailed bill with all charges
- **Session Management**: All data stored in Flask sessions
- **Print Functionality**: Print-ready invoice layout

## Requirements

- Python 3.7+
- Flask 2.0+

## Installation

1. **Extract the zip file**
   ```bash
   unzip hotel-management-system.zip
   cd hotel-management-system
   ```

2. **Install Flask**
   ```bash
   pip install flask
   ```

## Running the Application

1. **Run the application**
   ```bash
   flask run
   ```

   Or simply:
   ```bash
   python app.py
   ```

2. **Open your browser**
   Navigate to: `http://127.0.0.1:5000`

## Project Structure

```
hotel-management-system/
│
├── app.py                 # Main Flask application
├── static/
│   └── style.css         # Custom styles
├── templates/
│   └── index.html        # Main template
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Usage Guide

1. **Start with Customer Details**: Enter guest information, check-in/out dates, and room number
2. **Calculate Room Rent**: Select room type and number of nights
3. **Add Restaurant Charges**: Select food items and quantities
4. **Add Laundry Services**: Choose laundry services needed
5. **Add Game Charges**: Select games and hours played
6. **View Total Bill**: See complete invoice with all charges
7. **Print Bill**: Use the print button for a physical copy
8. **Reset System**: Start a new session for a new guest

## Room Types & Pricing

- **Deluxe**: ₹6,000 per night
- **Premium**: ₹5,000 per night
- **Standard**: ₹3,000 per night
- **Basic**: ₹2,000 per night

## Technical Details

- **Framework**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Session Storage**: Flask server-side sessions
- **Design**: Responsive design with light/dark mode support
- **No Database Required**: All data stored in Flask sessions

## Security Notes

- Change the `SECRET_KEY` in `app.py` before deploying to production
- Use a strong, randomly generated secret key
- Don't commit the secret key to version control

## Customization

- Modify prices in `templates/index.html`
- Add more room types, menu items, or services
- Customize styling in `static/style.css`
- Add database integration if needed

## Support

For issues or questions, please refer to Flask documentation:
https://flask.palletsprojects.com/

## License

MIT License - Free to use and modify
