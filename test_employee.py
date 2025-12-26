from employee import employee_details

def test_employee_details():
  expected_output=(
    "Employee Name:shree"\n
    "Employee ID:E101"\n
    "Department:HR"\n
    "Salary:45000"
    assert employee_details("shree","E101","HR",45000)==expected_output
