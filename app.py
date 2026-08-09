from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)
from werkzeug.security import generate_password_hash, check_password_hash

from database import db
from models import User, Trade


app = Flask(__name__)


# ==========================================
# CONFIGURATION
# ==========================================

app.config["SECRET_KEY"] = "change-this-secret-key"
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + os.path.join(BASE_DIR, "trade_diary.db")
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# ==========================================
# DATABASE
# ==========================================

db.init_app(app)


# ==========================================
# FLASK LOGIN
# ==========================================

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):

    return User.query.get(int(user_id))


# ==========================================
# HOME
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# REGISTER
# ==========================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")


        # Check passwords
        if password != confirm_password:

            flash("Passwords do not match.")

            return redirect(url_for("register"))


        # Check existing email
        existing_user = User.query.filter_by(
            email=email
        ).first()


        if existing_user:

            flash("Email is already registered.")

            return redirect(url_for("register"))


        # Hash password
        hashed_password = generate_password_hash(
            password
        )


        # Create user
        new_user = User(

            username=username,

            email=email,

            password=hashed_password
        )


        db.session.add(new_user)

        db.session.commit()


        flash("Account created successfully!")

        return redirect(url_for("login"))


    return render_template("register.html")


# ==========================================
# LOGIN
# ==========================================

# ==========================================
# LOGIN
# ==========================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(
            email=email
        ).first()

        if user and check_password_hash(
            user.password,
            password
        ):

            login_user(user)

            return redirect(
                url_for("dashboard")
            )

        flash("Invalid email or password.")

    return render_template("login.html")


# ==========================================
# DASHBOARD
# ==========================================

@app.route("/dashboard")
@login_required
def dashboard():

    return render_template(
        "dashboard.html"
    )


# ==========================================
# ADD TRADE
# ==========================================

@app.route("/add-trade", methods=["GET", "POST"])
@login_required
def add_trade():

    if request.method == "POST":

        trade_date = request.form.get("trade_date")
        symbol = request.form.get("symbol")
        option_type = request.form.get("option_type")
        trade_type = request.form.get("trade_type")

        entry_price = float(
            request.form.get("entry_price")
        )

        exit_price = float(
            request.form.get("exit_price")
        )

        stop_loss = request.form.get("stop_loss")
        target = request.form.get("target")

        quantity = int(
            request.form.get("quantity")
        )

        strategy = request.form.get("strategy")
        emotion = request.form.get("emotion")
        notes = request.form.get("notes")


        # Calculate P&L

        if trade_type == "BUY":

            pnl = (
                exit_price - entry_price
            ) * quantity

        else:

            pnl = (
                entry_price - exit_price
            ) * quantity


        trade = Trade(

            user_id=current_user.id,

            trade_date=trade_date,

            symbol=symbol,

            option_type=option_type,

            trade_type=trade_type,

            entry_price=entry_price,

            exit_price=exit_price,

            stop_loss=float(stop_loss)
            if stop_loss else None,

            target=float(target)
            if target else None,

            quantity=quantity,

            strategy=strategy,

            emotion=emotion,

            notes=notes,

            pnl=pnl
        )


        db.session.add(trade)

        db.session.commit()


        flash("Trade saved successfully!")

        return redirect(
            url_for("dashboard")
        )


    return render_template(
        "add_trade.html"
    )


# ==========================================
# LOGOUT
# ==========================================

@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("You have been logged out!")

    return redirect(
        url_for("home")
    )


# ==========================================
# CREATE DATABASE
# ==========================================

with app.app_context():

    db.create_all()


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)