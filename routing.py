def assign_employee(db, department):
    employees = db.query(Employee).filter(Employee.department == department).all()

    best = None
    best_score = -1

    for emp in employees:
        score = 0

        if emp.availability == "Available":
            score += 10

        score += max(0, 10 - emp.current_load)

        if score > best_score:
            best_score = score
            best = emp

    return best
