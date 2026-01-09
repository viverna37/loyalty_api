
from sqlalchemy import Column, Integer, String, DateTime, BigInteger, Text, Boolean, Float, Date, VARCHAR
from datetime import datetime

from sqlalchemy.sql.util import ColumnAdapter

from .db import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    telegram_id = Column(BigInteger, unique=True)
    username = Column(Text)
    full_name = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class Loyalty(Base):
    __tablename__ = 'loyalty'
    id = Column(Integer, primary_key=True)

    telegram_id = Column(BigInteger, unique=True)
    balance = Column(BigInteger, default=0)


class Operations(Base):
    __tablename__ = 'operations'
    id = Column(Integer, primary_key=True)

    telegram_id = Column(BigInteger)
    type = Column(Text, nullable=False)
    amount = Column(BigInteger)
    reason = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class BonusLots(Base):
    __tablename__ = 'bonus_lots'

    id = Column(Integer, primary_key=True)
    telegram_id = Column(BigInteger)

    amount_total = Column(Integer) #
    amount_left = Column(Integer) #
    expires_at = Column(DateTime) # дата сгорания
    created_at = Column(DateTime, default=datetime.utcnow)

class Events(Base):
    __tablename__ = 'events'
    id = Column(Integer, primary_key=True)
    telegram_id = Column(BigInteger)
    event_name = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class SpendIntents(Base):
    __tablename__ = "spend_intents"

    id = Column(Integer, primary_key=True)
    token = Column(String, unique=True, index=True)
    telegram_id = Column(BigInteger)
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime)
    used_at = Column(DateTime)
    used_by_admin_id = Column(BigInteger)
