# Campus Complaint Management System - Test Cases

## 1. Complaint Registration

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC01 | Enter valid complaint details | Complaint added successfully |
| TC02 | Submit without student name | Error message displayed |
| TC03 | Submit without roll number | Error message displayed |
| TC04 | Submit without description | Error message displayed |

## 2. Complaint Management

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC05 | View all complaints | All complaints displayed |
| TC06 | Update status to In Progress | Status updated |
| TC07 | Update status to Resolved | Status updated |
| TC08 | Delete a complaint | Complaint deleted |

## 3. Dashboard

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC09 | Check total complaints | Total count displayed |
| TC10 | Check pending complaints | Pending count displayed |
| TC11 | Check resolved complaints | Resolved count displayed |

## 4. Database

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC12 | Insert complaint | Data stored in database |
| TC13 | Retrieve complaints | Stored data retrieved |
| TC14 | Update complaint | Database updated |
| TC15 | Delete complaint | Data removed from database |

## 5. Docker Testing

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC16 | Build Docker image | Image created successfully |
| TC17 | Run Docker container | Container starts successfully |
| TC18 | Open localhost:5000 | Application loads successfully |

Note: Update the test results after actually executing each test.