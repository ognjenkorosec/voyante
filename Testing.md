# Voyante – Testing Documentation

## 1. Overview

This document describes the manual functional testing performed on the Voyante application.

The purpose of testing was to verify that the main employee-facing functionalities work correctly, that business rules are enforced, and that invalid operations do not result in incorrect database changes.

All tests were performed manually using the application's employee interface and the MariaDB database.

## 2. Test Environment

- Application: Voyante
- Backend: Python and Flask
- Database: MariaDB
- ORM: Flask-SQLAlchemy
- Frontend: HTML, CSS, JavaScript and Jinja2
- Testing approach: Manual functional testing

## 3. Test Cases

### TC-01 – Successful Travel Arrangement Creation

**Objective:** Verify that an employee can create a travel arrangement using valid data.

**Steps:**
1. Log in as an employee.
2. Open the travel arrangements section.
3. Select the option to create a new arrangement.
4. Enter all required information.
5. Select accommodation units, transport services and excursions.
6. Submit the form.

**Expected result:** The arrangement and its associated records are successfully saved in the database.

**Actual result:** The arrangement is successfully created and displayed in the arrangements overview.

**Status:** PASSED

---

### TC-02 – Missing Required Fields

**Objective:** Verify that the application rejects incomplete forms.

**Steps:**
1. Open the new arrangement form.
2. Leave one or more required fields empty.
3. Submit the form.

**Expected result:** The application displays an error message and does not create the arrangement.

**Actual result:** The application rejects the submission and displays an appropriate error message.

**Status:** PASSED

---

### TC-03 – Invalid Arrangement Price

**Objective:** Verify that zero and negative arrangement prices are rejected.

**Steps:**
1. Open the new arrangement form.
2. Enter zero or a negative value as the arrangement price.
3. Complete the remaining required fields.
4. Submit the form.

**Expected result:** The application rejects the price and does not create the arrangement.

**Actual result:** The application displays an error message indicating that the arrangement price must be greater than zero.

**Status:** PASSED

---

### TC-04 – Invalid or Missing Dates

**Objective:** Verify that all four date fields are required and that invalid date values are rejected.

**Steps:**
1. Open the new arrangement form.
2. Submit the form with one date field missing.
3. Repeat the test using an invalid chronological date sequence.
4. Observe the application's response.

**Expected result:** The application rejects the submission, displays an error message and does not create the arrangement.

**Actual result:** The application displays an error message and redirects the employee to the arrangement form. Previously entered form values are cleared.

**Status:** PASSED

---

### TC-05 – Chronological Date Validation

**Objective:** Verify that arrangement dates follow the required chronological order.

**Steps:**
1. Enter a sales end date earlier than the sales start date.
2. Repeat with a sales end date later than the departure date.
3. Repeat with a return date earlier than the departure date.
4. Submit each form.

**Expected result:** The application rejects each invalid date sequence and displays an error message.

**Actual result:** Invalid date sequences are rejected by the application.

**Status:** PASSED

---

### TC-06 – Accommodation Unit Validation

**Objective:** Verify that only accommodation units belonging to the selected accommodation can be associated with an arrangement.

**Steps:**
1. Open the new arrangement form.
2. Select an accommodation.
3. Attempt to submit a unit that belongs to a different accommodation.
4. Submit the form.

**Expected result:** The application rejects the selection because the unit does not belong to the selected accommodation.

**Actual result:** The application rejects invalid accommodation unit selections.

**Status:** PASSED

---

### TC-07 – Travel Arrangement Update

**Objective:** Verify that an employee can update an existing arrangement and its associated services.

**Steps:**
1. Open the arrangements overview.
2. Select an existing arrangement for editing.
3. Change its information and selected accommodation units, transport services or excursions.
4. Save the changes.
5. Reopen the arrangement to verify the updated information.

**Expected result:** The arrangement and its associated records are updated correctly.

**Actual result:** The changes are successfully saved and displayed.

**Status:** PASSED

---

### TC-08 – Preventing Deletion of Arrangements with Reservations

**Objective:** Verify that an arrangement with existing reservations cannot be deleted.

**Steps:**
1. Open the arrangements overview.
2. Select an arrangement that has at least one existing reservation.
3. Attempt to delete it.

**Expected result:** The application prevents deletion and displays an appropriate message.

**Actual result:** The deletion is blocked because the arrangement has existing reservations.

**Status:** PASSED

---

### TC-09 – Successful Travel Arrangement Deletion

**Objective:** Verify that an arrangement without existing reservations can be deleted.

**Steps:**
1. Open the arrangements overview.
2. Select an arrangement without existing reservations.
3. Confirm the deletion.
4. Check the arrangements overview.

**Expected result:** The arrangement and its associated relationship records are deleted from the database.

**Actual result:** The arrangement is successfully deleted and no longer appears in the overview.

**Status:** PASSED

---

### TC-10 – Search and Filtering

**Objective:** Verify that employees can search for arrangements and reservations.

**Steps:**
1. Open the arrangements overview.
2. Enter a search term that matches an existing arrangement.
3. Repeat with a search term that does not match any arrangement.
4. Perform the same checks in the reservations overview.

**Expected result:** Matching records are displayed, while records that do not match the search term are hidden. An appropriate message is displayed when there are no results.

**Actual result:** Search and filtering work correctly in the arrangements and reservations overviews.

**Status:** PASSED

## 4. Testing Summary

The manual tests covered the main employee-facing application workflows:

- Creating travel arrangements.
- Validating required fields, prices and dates.
- Validating relationships between accommodation units and accommodations.
- Updating arrangements and associated services.
- Applying business rules when deleting arrangements.
- Searching and filtering arrangements and reservations.

The performed tests confirmed that the tested application workflows behaved as expected.

## 5. Testing Limitations

Testing was performed manually in a local development environment.

No automated testing framework was implemented.

The tests focused on the employee-facing functionality selected for the scope of the academic project. Customer reservation creation, modification and cancellation workflows are outside the scope of the implemented application.