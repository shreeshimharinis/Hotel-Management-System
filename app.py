from flask import Flask, render_template, session, redirect, url_for, request, jsonify
import secrets

app = Flask(__name__)

# IMPORTANT: Change this secret key in production!
# Generate a secure key using: python -c "import secrets; print(secrets.token_hex(16))"
app.secret_key = secrets.token_hex(16)

# Configure session
app.config['SESSION_TYPE'] = 'filesystem'
app.config['PERMANENT_SESSION_LIFETIME'] = 3600  # 1 hour

@app.route('/')
def index():
    """Main page - Hotel Management System"""
    # Initialize session data if not exists
    if 'hotel_data' not in session:
        session['hotel_data'] = {
            'customer': {},
            'roomRent': 0,
            'restaurant': 0,
            'laundry': 0,
            'games': 0
        }
    return render_template('index.html')

@app.route('/save-customer', methods=['POST'])
def save_customer():
    """Save customer details to session"""
    data = request.json
    if 'hotel_data' not in session:
        session['hotel_data'] = {}

    session['hotel_data']['customer'] = {
        'name': data.get('name'),
        'address': data.get('address'),
        'checkin': data.get('checkin'),
        'checkout': data.get('checkout'),
        'roomNumber': data.get('roomNumber')
    }
    session.modified = True
    return jsonify({'status': 'success', 'message': 'Customer details saved'})

@app.route('/save-room', methods=['POST'])
def save_room():
    """Save room rent to session"""
    data = request.json
    if 'hotel_data' not in session:
        session['hotel_data'] = {}

    session['hotel_data']['roomRent'] = data.get('total', 0)
    session.modified = True
    return jsonify({'status': 'success', 'message': 'Room rent saved'})

@app.route('/save-restaurant', methods=['POST'])
def save_restaurant():
    """Save restaurant bill to session"""
    data = request.json
    if 'hotel_data' not in session:
        session['hotel_data'] = {}

    session['hotel_data']['restaurant'] = data.get('total', 0)
    session.modified = True
    return jsonify({'status': 'success', 'message': 'Restaurant bill saved'})

@app.route('/save-laundry', methods=['POST'])
def save_laundry():
    """Save laundry bill to session"""
    data = request.json
    if 'hotel_data' not in session:
        session['hotel_data'] = {}

    session['hotel_data']['laundry'] = data.get('total', 0)
    session.modified = True
    return jsonify({'status': 'success', 'message': 'Laundry bill saved'})

@app.route('/save-games', methods=['POST'])
def save_games():
    """Save games bill to session"""
    data = request.json
    if 'hotel_data' not in session:
        session['hotel_data'] = {}

    session['hotel_data']['games'] = data.get('total', 0)
    session.modified = True
    return jsonify({'status': 'success', 'message': 'Games bill saved'})

@app.route('/get-session-data', methods=['GET'])
def get_session_data():
    """Retrieve all session data"""
    if 'hotel_data' not in session:
        session['hotel_data'] = {
            'customer': {},
            'roomRent': 0,
            'restaurant': 0,
            'laundry': 0,
            'games': 0
        }
    return jsonify(session['hotel_data'])

@app.route('/reset-session', methods=['POST'])
def reset_session():
    """Clear all session data"""
    session['hotel_data'] = {
        'customer': {},
        'roomRent': 0,
        'restaurant': 0,
        'laundry': 0,
        'games': 0
    }
    session.modified = True
    return jsonify({'status': 'success', 'message': 'Session reset'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
