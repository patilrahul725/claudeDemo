import os
from datetime import datetime, date
from flask import Flask, render_template, jsonify, request
from models import db, Event

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///events.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


@app.route('/')
def index():
    today = date.today().isoformat()
    return render_template('dashboard.html', today=today)


@app.route('/api/events')
def get_events():
    date_param = request.args.get('date')

    if not date_param:
        return jsonify({'error': 'missing date parameter'}), 400

    try:
        parsed_date = datetime.strptime(date_param, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({'error': 'invalid date format, expected YYYY-MM-DD'}), 400

    events = Event.query.filter_by(date=parsed_date).order_by(Event.start_time).all()

    return jsonify({
        'events': [e.to_dict() for e in events],
        'date': date_param
    })


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
