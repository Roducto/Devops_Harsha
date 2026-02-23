import json, os
import uuid

class EmployeeService:
    def __init__(self):
        self.path = os.path.join(os.getcwd(), "data", "employees.json")
        with open(self.path) as f:
            self.employees = json.load(f)

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.employees, f, indent=4)

    def get_all(self):
        return self.employees

    def get(self, emp_id):
        return next((e for e in self.employees if e["id"] == emp_id), None)

    def create(self, data):
        new_employee = {
            "id": str(uuid.uuid4()),   # Generate unique ID
            **data
        }
        self.employees.append(new_employee)
        self.save()
        return new_employee

    def update(self, emp_id, data):
        emp = self.get(emp_id)
        if not emp:
            return None
        emp.update(data)
        self.save()
        return emp

    def delete(self, emp_id):
        emp = self.get(emp_id)
        if not emp:
            return False
        self.employees.remove(emp)
        self.save()
        return True