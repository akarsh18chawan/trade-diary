from database import db
from flask_login import UserMixin


class User(UserMixin, db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )


class Trade(db.Model):

    __tablename__ = "trades"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    trade_date = db.Column(
        db.String(20),
        nullable=False
    )

    symbol = db.Column(
        db.String(50),
        nullable=False
    )

    option_type = db.Column(
        db.String(10)
    )

    trade_type = db.Column(
        db.String(10),
        nullable=False
    )

    entry_price = db.Column(
        db.Float,
        nullable=False
    )

    exit_price = db.Column(
        db.Float
    )

    stop_loss = db.Column(
        db.Float
    )

    target = db.Column(
        db.Float
    )

    quantity = db.Column(
        db.Integer,
        nullable=False
    )

    strategy = db.Column(
        db.String(100)
    )

    emotion = db.Column(
        db.String(50)
    )

    notes = db.Column(
        db.Text
    )

    pnl = db.Column(
        db.Float,
        default=0
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )