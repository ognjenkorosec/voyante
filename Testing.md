# Voyante – Testing Documentation

## 1. Overview

This document records the manual functional tests that were executed on the Voyante application and reported as passed.

The tests focus on the implemented employee-facing functionality, including authentication, catalog management, travel arrangement management, reservation overview, input validation, and application configuration.

Only successfully completed tests are included in this document. Tests that were not completed or could not be performed are intentionally omitted and are not presented as passed.

## 2. Test Environment

- Application: Voyante
- Backend: Python and Flask
- Database: MariaDB
- ORM: Flask-SQLAlchemy / SQLAlchemy
- Frontend: HTML, CSS, JavaScript, and Jinja2
- Testing approach: Manual functional testing in a local development environment

## 3. Test Cases

### TC-01 – Successful Employee Login

**Objective:** Verify that an employee can log in using valid credentials.

**Steps:**
1. Open the employee login page.
2. Enter the email address of an existing employee.
3. Enter the employee's correct password.
4. Submit the login form.

**Expected result:** The employee is authenticated and redirected to the employee dashboard.

**Actual result:** Login completed successfully and the employee dashboard was displayed.

**Status:** PASSED

---

### TC-02 – Login with an Incorrect Password

**Objective:** Verify that an employee cannot log in using an incorrect password.

**Steps:**
1. Open the employee login page.
2. Enter the email address of an existing employee.
3. Enter an incorrect password.
4. Submit the login form.

**Expected result:** Login is rejected and an appropriate error message is displayed. The employee is not granted access to the employee dashboard.

**Actual result:** The application rejected the login attempt and displayed an error message.

**Status:** PASSED

---

### TC-03 – Login with a Non-Existent Employee Account

**Objective:** Verify that login is rejected when the email address does not belong to an existing employee.

**Steps:**
1. Open the employee login page.
2. Enter an email address that is not registered in the employee table.
3. Enter any password.
4. Submit the login form.

**Expected result:** Login is rejected and the application displays an appropriate error message without exposing an application exception.

**Actual result:** The application rejected the login attempt and displayed an error message.

**Status:** PASSED

---

### TC-04 – Restricting Access to Employee Pages Without Login

**Objective:** Verify that employee pages are not accessible to unauthenticated users.

**Steps:**
1. Log in as an employee.
2. Log out.
3. Directly open the employee dashboard, arrangements, catalog, and reservations URLs in the browser.

**Expected result:** Access to employee pages is denied and the user is redirected to the login page.

**Actual result:** The application redirected unauthenticated requests to the employee login page.

**Status:** PASSED

---

### TC-05 – Adding a New Tourist Destination

**Objective:** Verify that an employee can add a new place to the catalog.

**Steps:**
1. Log in as an employee and open the catalog.
2. Enter a place and country that do not already exist in the database.
3. Submit the form.

**Expected result:** The new place is saved and appears in the catalog.

**Actual result:** A new place that did not previously exist in the database was successfully added.

**Status:** PASSED

---

### TC-06 – Preventing Duplicate Tourist Destinations

**Objective:** Verify that the application prevents the same place from being added more than once for the same country.

**Steps:**
1. Open the catalog.
2. Submit a place and country combination that already exists.

**Expected result:** The application rejects the duplicate and does not create another matching place record.

**Actual result:** The application rejected the duplicate destination.

**Status:** PASSED

---

### TC-07 – Adding Different Accommodation Types

**Objective:** Verify that different accommodation types are stored and displayed correctly.

**Steps:**
1. Open the accommodation section of the catalog.
2. Add an accommodation with the type `Hotel`.
3. Add another accommodation with the type `Resort`.
4. Review the accommodation list and the corresponding database records.

**Expected result:** Both accommodations are displayed. Their business-partner category is stored as `Smeštaj`, while their specific accommodation types are stored as `Hotel` and `Resort` respectively.

**Actual result:** Both accommodations were added and appeared in the accommodation list. The database query confirmed that their partner records existed with the `Smeštaj` category and the corresponding accommodation types.

**Status:** PASSED

---

### TC-08 – Preventing Duplicate Accommodations

**Objective:** Verify that an accommodation already present in the catalog cannot be added again.

**Steps:**
1. Open the accommodation section of the catalog.
2. Submit an accommodation with a name that already exists in the accommodation catalog.

**Expected result:** The application rejects the duplicate accommodation and does not create another accommodation record.

**Actual result:** The application rejected the duplicate accommodation.

**Status:** PASSED

---

### TC-09 – Adding an Accommodation Unit

**Objective:** Verify that an employee can add an accommodation unit to an existing accommodation.

**Steps:**
1. Open the accommodation-unit section of the catalog.
2. Select an existing accommodation.
3. Enter a unique unit designation, unit type, capacity, and description.
4. Submit the form.

**Expected result:** The unit is saved and associated with the selected accommodation.

**Actual result:** The accommodation unit was successfully added.

**Status:** PASSED

---

### TC-10 – Validating Accommodation Unit Capacity and Duplicate Designations

**Objective:** Verify that invalid capacities and duplicate unit designations are rejected.

**Steps:**
1. Attempt to add an accommodation unit with a capacity of zero.
2. Repeat with a negative capacity.
3. Attempt to add another unit using a designation that already exists within the same accommodation.

**Expected result:** Invalid capacities and duplicate designations are rejected, and no invalid or duplicate unit is created.

**Actual result:** The application rejected the invalid capacity values and the duplicate unit designation.

**Status:** PASSED

---

### TC-11 – Adding Transport Services and Excursions

**Objective:** Verify that employees can add transport services and excursions to the catalog.

**Steps:**
1. Add a transport service using existing transport-provider and place records.
2. Add an excursion using existing place, guide, and transport records.
3. Review the catalog.

**Expected result:** Both records are saved and displayed with their selected related data.

**Actual result:** The transport service and excursion were successfully added.

**Status:** PASSED

---

### TC-12 – Successful Travel Arrangement Creation

**Objective:** Verify that an employee can create a travel arrangement using valid data.

**Steps:**
1. Open the travel arrangements section.
2. Select the option to create a new arrangement.
3. Enter all required information.
4. Select accommodation units, transport services, and excursions.
5. Submit the form.

**Expected result:** The arrangement and its associated records are saved, and the arrangement appears in the arrangements overview.

**Actual result:** The arrangement was successfully created and displayed in the arrangements overview.

**Status:** PASSED

---

### TC-13 – Missing Required Fields

**Objective:** Verify that incomplete arrangement forms are rejected.

**Steps:**
1. Open the new arrangement form.
2. Leave one or more required fields empty.
3. Submit the form.

**Expected result:** The application rejects the submission, displays an appropriate error message, and does not create the arrangement.

**Actual result:** The application rejected the incomplete submission and displayed an error message.

**Status:** PASSED

---

### TC-14 – Invalid Travel Arrangement Price

**Objective:** Verify that zero and negative arrangement prices are rejected.

**Steps:**
1. Open the new arrangement form.
2. Enter a price of zero and submit the form with the other required fields completed.
3. Repeat using a negative price.

**Expected result:** Both prices are rejected and the application displays an appropriate validation message. No arrangement is created.

**Actual result:** The application rejected the invalid prices and displayed a validation message.

**Status:** PASSED

---

### TC-15 – Chronological Date Validation

**Objective:** Verify that arrangement dates follow the required chronological order.

**Steps:**
1. Enter a sales end date earlier than the sales start date and submit the form.
2. Repeat with a sales end date later than the departure date.
3. Repeat with a return date earlier than the departure date.

**Expected result:** Each invalid date sequence is rejected and an appropriate error message is displayed.

**Actual result:** The application rejected the invalid chronological date sequences.

**Status:** PASSED

---

### TC-16 – Preventing Duplicate Travel Arrangement Creation

**Objective:** Verify that an arrangement matching an existing arrangement according to the application's duplicate-checking criteria cannot be created.

**Steps:**
1. Open the new arrangement form.
2. Enter the same arrangement name, accommodation, departure date, and return date as an existing arrangement.
3. Submit the form.

**Expected result:** The application rejects the duplicate arrangement and displays an appropriate message.

**Actual result:** The application rejected the duplicate arrangement.

**Status:** PASSED

---

### TC-17 – Successful Travel Arrangement Update

**Objective:** Verify that an employee can update an arrangement that has no reservations.

**Steps:**
1. Open the arrangements overview.
2. Select an arrangement without reservations for editing.
3. Change its information and, where applicable, its associated accommodation units, transport services, or excursions.
4. Save the changes.
5. Reopen the arrangement to review the updated information.

**Expected result:** The arrangement and its associated records are updated correctly.

**Actual result:** The changes were successfully saved and displayed.

**Status:** PASSED

---

### TC-18 – Preventing Duplicate Arrangements During Update

**Objective:** Verify that editing an arrangement cannot create a duplicate of another arrangement.

**Steps:**
1. Open an arrangement without reservations for editing.
2. Change its name, accommodation, and travel dates so that they match another existing arrangement according to the duplicate-checking criteria.
3. Submit the changes.

**Expected result:** The application rejects the update and preserves the original arrangement data.

**Actual result:** The application rejected the duplicate arrangement update.

**Status:** PASSED

---

### TC-19 – Preventing Updates to Arrangements with Reservations

**Objective:** Verify that an arrangement with an existing reservation cannot be edited.

**Steps:**
1. Open the arrangements overview.
2. Select an arrangement that has at least one reservation.
3. Attempt to open its edit form.

**Expected result:** The application blocks access to the edit form and displays an appropriate message.

**Actual result:** The application prevented the edit operation for an arrangement with a reservation.

**Status:** PASSED

---

### TC-20 – Arrangement Deletion Rules

**Objective:** Verify that arrangements with reservations cannot be deleted, while arrangements without reservations can be deleted.

**Steps:**
1. Attempt to delete an arrangement that has at least one reservation.
2. Select a different arrangement that has no reservations.
3. Delete the arrangement and review the arrangements overview.

**Expected result:** Deletion of the reserved arrangement is blocked. The arrangement without reservations is deleted together with its associated relationship records.

**Actual result:** The application blocked deletion of the reserved arrangement and successfully deleted the arrangement without reservations.

**Status:** PASSED

---

### TC-21 – Searching Arrangements and Reservations

**Objective:** Verify that employees can search the arrangements and reservations overviews.

**Steps:**
1. Open the arrangements overview and search for an existing arrangement.
2. Search for a term that does not match any arrangement.
3. Repeat the checks in the reservations overview.

**Expected result:** Matching records are displayed, non-matching records are hidden, and an appropriate message is displayed when there are no matching results.

**Actual result:** Search and filtering worked correctly in both overviews.

**Status:** PASSED

---

### TC-22 – Flash Messages

**Objective:** Verify that success and error messages are displayed to employees after relevant operations.

**Steps:**
1. Trigger an unsuccessful login attempt.
2. Submit an invalid arrangement form.
3. Trigger an unsuccessful arrangement update.
4. Attempt an invalid catalog operation.
5. Review the displayed messages.

**Expected result:** Relevant messages are displayed to the employee and are not duplicated.

**Actual result:** The application displayed the relevant messages correctly.

**Status:** PASSED

---

### TC-23 – Stable Flask Secret Key

**Objective:** Verify that the Flask secret key remains stable across application restarts and that the employee session remains valid.

**Steps:**
1. Log in as an employee.
2. Stop the Flask development server.
3. Restart the application without changing the local `.env` file.
4. Refresh the employee page.

**Expected result:** The application starts successfully using the key from `.env`, and the existing employee session remains valid.

**Actual result:** The application restarted successfully and the employee session remained valid.

**Status:** PASSED

---

## 4. Testing Summary

A total of 23 manually executed test cases are recorded as passed in this document. They cover:

- Employee authentication and access control.
- Catalog creation and duplicate prevention.
- Accommodation types and accommodation-unit validation.
- Transport-service and excursion creation.
- Travel arrangement creation, validation, and duplicate prevention.
- Travel arrangement updates and restrictions for arrangements with reservations.
- Arrangement deletion rules.
- Search functionality and flash messages.
- Stable Flask session configuration using a local environment variable.

## 5. Testing Limitations

Testing was performed manually in a local development environment. No automated testing framework was implemented.

The tests cover the employee-facing functionality selected for the project. Customer reservation creation, modification, and cancellation workflows are outside the scope of the implemented application.