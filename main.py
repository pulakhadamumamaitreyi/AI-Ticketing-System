from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from ai_service import analyze_ticket
from routing import assign_employee

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🎯 Create Ticket
@app.post("/tickets/")
def create_ticket(user_input: str, db: Session = Depends(get_db)):
    
    ai_result = analyze_ticket(user_input)

    ticket = models.Ticket(
        user_input=user_input,
        category=ai_result["category"],
        summary=ai_result["summary"],
        severity=ai_result["severity"],
        resolution_type=ai_result["resolution_type"],
        sentiment=ai_result["sentiment"],
        department=ai_result["department"],
        suggested_employee=ai_result["suggested_employee"],
        confidence=ai_result["confidence"],
        estimated_time=ai_result["estimated_time"]
    )

    # 🧠 Auto resolve
    if ai_result["resolution_type"].lower() == "auto-resolve":
        ticket.status = "Resolved"
        ticket.auto_response = f"""
Hello,

{ai_result["summary"]}

Please follow standard steps.

Was this helpful? 👍 / 👎
"""
    else:
        emp = assign_employee(db, ai_result["department"])
        if emp:
            ticket.status = "Assigned"
            ticket.suggested_employee = emp.name
            emp.current_load += 1

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket


# 📄 Get all tickets
@app.get("/tickets/")
def get_tickets(db: Session = Depends(get_db)):
    return db.query(models.Ticket).all()


# 👨‍💼 Add employee
@app.post("/employees/")
def add_employee(name: str, email: str, department: str, db: Session = Depends(get_db)):
    emp = models.Employee(
        name=name,
        email=email,
        department=department
    )
    db.add(emp)
    db.commit()
    return emp
