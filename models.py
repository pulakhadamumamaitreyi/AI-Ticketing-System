from sqlalchemy import Column, Integer, String, Text, Float
from database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    user_input = Column(Text)

    category = Column(String)
    summary = Column(Text)
    severity = Column(String)
    resolution_type = Column(String)
    sentiment = Column(String)
    department = Column(String)
    suggested_employee = Column(String)
    confidence = Column(String)
    estimated_time = Column(String)

    status = Column(String, default="New")
    auto_response = Column(Text, nullable=True)


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    department = Column(String)
    skills = Column(String)  # comma-separated
    current_load = Column(Integer, default=0)
    availability = Column(String, default="Available")
