from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import date, time

# -------------------- Flask App Setup --------------------
app = Flask(__name__)
CORS(app)

# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///matchmyride.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# -------------------- Models --------------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    gender = db.Column(db.String(10))
    role = db.Column(db.String(10))  # driver/passenger
    safety_score = db.Column(db.Float, default=5.0)

class Ride(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    driver_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    start_location = db.Column(db.String(200))
    end_location = db.Column(db.String(200))
    date = db.Column(db.Date)
    time = db.Column(db.Time)
    cost = db.Column(db.Float)
    status = db.Column(db.String(20), default='scheduled')

# -------------------- Create DB Tables --------------------
with app.app_context():
    db.create_all()

# -------------------- Routes --------------------
@app.route('/')
def home():
    return {"message": "MatchMyRide backend is running"}

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    if User.query.filter_by(email=data['email']).first():
        return {"message": "Email already registered"}, 400

    new_user = User(
        name=data['name'],
        email=data['email'],
        gender=data['gender'],
        role=data['role']
    )
    db.session.add(new_user)
    db.session.commit()  # commit to get ID

    return {
        "message": "User registered successfully",
        "user_id": new_user.id,
        "role": new_user.role
    }

@app.route('/create_ride', methods=['POST'])
def create_ride():
    try:
        data = request.json
        driver_id = data.get("driver_id")
        driver = User.query.get(driver_id)
        if not driver or driver.role != "driver":
            return {"message": "Invalid driver ID"}, 400

        new_ride = Ride(
            driver_id=driver.id,
            start_location=data.get("start_location"),
            end_location=data.get("end_location"),
            date=data.get("date"),
            time=data.get("time"),
            cost=data.get("cost")
        )
        db.session.add(new_ride)
        db.session.commit()
        return {"message": "Ride created successfully"}

    except Exception as e:
        # This will print the actual error in your terminal
        print("Error creating ride:", e)
        return {"message": "Server error while creating ride"}, 500

# -------------------- List All Rides --------------------
@app.route('/rides', methods=['GET'])
def list_rides():
    rides = Ride.query.all()
    rides_list = []
    for r in rides:
        rides_list.append({
            "id": r.id,
            "driver_id": r.driver_id,
            "start_location": r.start_location,
            "end_location": r.end_location,
            "date": r.date,
            "time": r.time,
            "cost": r.cost
        })
    return {"rides": rides_list}

# -------------------- Match Ride --------------------
@app.route('/match_ride', methods=['POST'])
def match_ride():
    data = request.json
    matched = Ride.query.filter_by(
        start_location=data['start_location'],
        end_location=data['end_location'],
        date=data['date']
    ).all()

    matched_list = []
    for r in matched:
        matched_list.append({
            "id": r.id,
            "driver_id": r.driver_id,
            "start_location": r.start_location,
            "end_location": r.end_location,
            "date": r.date,
            "time": r.time,
            "cost": r.cost
        })
    return {"matched_rides": matched_list}

# -------------------- List all users (temporary for testing) --------------------
@app.route('/users', methods=['GET'])
def list_users():
    users = User.query.all()
    users_list = []
    for u in users:
        users_list.append({
            "id": u.id,
            "name": u.name,
            "email": u.email,
            "role": u.role
        })
    return {"users": users_list}

# -------------------- Run App --------------------
if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
