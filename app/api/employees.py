from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.services.employee_service import EmployeeService

employees_bp = Blueprint("employees", __name__)
service = EmployeeService()

# -------------------------------------------------
# LIST ALL EMPLOYEES
# -------------------------------------------------
@employees_bp.get("")
@employees_bp.get("/")
@jwt_required()
def list_employees():
    employees = service.get_all()
    return jsonify({
        "count": len(employees),
        "employees": employees
    }), 200

# -------------------------------------------------
# CREATE EMPLOYEE
# -------------------------------------------------
@employees_bp.post("")
@employees_bp.post("/")
@jwt_required()
def create_employee():
    data = request.get_json()
    employee = service.create(data)
    return jsonify({"employee": employee}), 201

# -------------------------------------------------
# GET EMPLOYEE BY ID
# -------------------------------------------------
@employees_bp.get("/<emp_id>")
@employees_bp.get("/<emp_id>/")
@jwt_required()
def get_employee(emp_id):
    emp = service.get(emp_id)
    if not emp:
        return jsonify({"error": "Employee not found"}), 404
    return jsonify(emp), 200   # <-- FIXED

# -------------------------------------------------
# UPDATE EMPLOYEE
# -------------------------------------------------
@employees_bp.put("/<emp_id>")
@employees_bp.put("/<emp_id>/")
@jwt_required()
def update_employee(emp_id):
    updated = service.update(emp_id, request.get_json())
    if not updated:
        return jsonify({"error": "Employee not found"}), 404
    return jsonify({"employee": updated}), 200

# -------------------------------------------------
# DELETE EMPLOYEE
# -------------------------------------------------
@employees_bp.delete("/<emp_id>")
@employees_bp.delete("/<emp_id>/")
@jwt_required()
def delete_employee(emp_id):
    ok = service.delete(emp_id)
    if not ok:
        return jsonify({"error": "Employee not found"}), 404
    return jsonify({"message": "Employee deleted"}), 200