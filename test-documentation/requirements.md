# Password Generator — Requirements Document

## 1. Functional Requirements

| ID | Requirement | Description |
|---|---|---|
| FR-01 | Password Generation | Generate random passwords. |
| FR-02 | Password Length | Allow users to specify password length. |
| FR-03 | Uppercase Characters | Support uppercase letters (A–Z). |
| FR-04 | Lowercase Characters | Support lowercase letters (a–z). |
| FR-05 | Numeric Characters | Support numbers (0–9). |
| FR-06 | Special Characters | Support special characters. |
| FR-07 | Copy Password | Allow users to copy generated passwords. |
| FR-08 | Input Validation | Reject invalid password configurations. |
| FR-09 | Password Regeneration | Generate new passwords using the same configuration. |

## 2. Business Rules

| ID | Business Rule |
|---|---|
| BR-01 | Minimum password length is 8 characters. |
| BR-02 | Maximum password length is 64 characters. |
| BR-03 | Default password length is 12 characters. |
| BR-04 | At least one character category must be selected. |
| BR-05 | Generated passwords must contain only characters from selected categories. |
| BR-06 | Passwords must be generated using Python's `secrets` module. |
| BR-07 | Generated passwords must not be stored or logged. |
| BR-08 | Every selected character category must be represented at least once in the generated password. |

## 3. Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-01 | Password generation should complete within 1 second under normal conditions. |
| NFR-02 | The UI should be responsive and user-friendly. |
| NFR-03 | The application should support modern browsers. |
| NFR-04 | Password generation must use a cryptographically secure random generator. |
| NFR-05 | Passwords must not be exposed in application logs. |
| NFR-06 | Input validation must happen before password generation. |

## 4. Acceptance Criteria

- AC-01: Default password length is 12 and all character categories are selected.
- AC-02: Valid password lengths between 8 and 64 generate passwords of the requested length.
- AC-03: Every selected category is represented, and unselected categories are excluded.
- AC-04: Disabling all character categories displays a validation message.
- AC-05: Copying a generated password places it on the clipboard and displays confirmation.

## 5. Testing Scope

- Unit Testing
- Integration Testing
- UI Testing
- End-to-End Testing
- Negative Testing
- Boundary Value Analysis
- Equivalence Partitioning
- Decision Table Testing
- State Transition Testing

## 6. Technology Stack

- Python
- Flask
- HTML, CSS and JavaScript
- Pytest
- Selenium
- Git and GitHub
