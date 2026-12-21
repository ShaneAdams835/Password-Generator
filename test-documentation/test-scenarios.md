# Password Generator — Test Scenarios

## 1. Password Generation

| Scenario ID | Test Scenario | Priority |
|---|---|---|
| TS-001 | Verify password generation using default settings. | High |
| TS-002 | Verify password generation with a custom length. | High |
| TS-003 | Verify password generation with uppercase characters only. | High |
| TS-004 | Verify password generation with lowercase characters only. | High |
| TS-005 | Verify password generation with numbers only. | High |
| TS-006 | Verify password generation with special characters only. | High |
| TS-007 | Verify password generation using multiple character categories. | High |
| TS-008 | Verify generated password contains at least one character from every selected category. | High |
| TS-009 | Verify generated password excludes unselected character categories. | High |
| TS-010 | Verify password regeneration using the same configuration. | Medium |

## 2. Password Length Validation

| Scenario ID | Test Scenario | Priority |
|---|---|---|
| TS-011 | Verify password generation at the minimum allowed length (8). | High |
| TS-012 | Verify password generation at the maximum allowed length (64). | High |
| TS-013 | Verify application behavior when password length is below the minimum. | High |
| TS-014 | Verify application behavior when password length exceeds the maximum. | High |

## 3. Input Validation

| Scenario ID | Test Scenario | Priority |
|---|---|---|
| TS-015 | Verify validation when all character categories are disabled. | High |
| TS-016 | Verify validation messages are displayed correctly. | Medium |

## 4. UI Testing

| Scenario ID | Test Scenario | Priority |
|---|---|---|
| TS-017 | Verify all application UI elements are displayed correctly. | High |
| TS-018 | Verify default slider value and character selections. | Medium |
| TS-019 | Verify password length value updates when the slider changes. | Medium |
| TS-020 | Verify Generate Password button functionality. | High |
| TS-021 | Verify Copy button functionality. | High |
| TS-022 | Verify Copy button is disabled before password generation. | Medium |
| TS-023 | Verify responsive UI behavior across different viewport sizes. | Medium |

## 5. Error Handling and End-to-End Testing

| Scenario ID | Test Scenario | Priority |
|---|---|---|
| TS-024 | Verify application behavior when password generation fails. | Medium |
| TS-025 | Verify the complete workflow from opening the application to generating a password. | High |
| TS-026 | Verify the complete workflow from password generation to clipboard copying. | High |
| TS-027 | Verify the application remains usable after validation errors. | Medium |

## 6. Testing Techniques

The following black-box and complementary testing techniques will be used:

- Equivalence Partitioning
- Boundary Value Analysis
- Decision Table Testing
- State Transition Testing
- Negative Testing
- Exploratory Testing
