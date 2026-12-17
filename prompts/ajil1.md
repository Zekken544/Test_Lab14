# Ажил 1 — AI prompt ба анхны хариулт

- AI: GitHub Copilot
- Model: Copilot Fusion (mai-code-2-flash)
- Date: 2026-12-16

## Prompt

Generate 12–15 login test cases using only these requirements:
R1. The user enters their registered email.
R2. A correct password opens the Dashboard.
R3. Three incorrect password attempts temporarily lock the account.
R4. A password visibility toggle is available.
R5. An empty email displays a validation error.

Include functional, negative, boundary, and security cases where supported.
For each case provide ID, requirement, steps, and expected result.
Put assumptions and unspecified behavior under “Clarifying questions”.
Do not invent lock duration, password rules, email normalization, or security controls.
Return the cases as a Markdown table.

## Original response

| ID | Requirement | Steps | Expected result |
| ---- | ----------- | ----- | --------------- |
| TC01 | R1, R2 | 1. Enter a registered email. 2. Enter the correct password. 3. Submit the login form. | The user is redirected to or can view the Dashboard. |
| TC02 | R1 | 1. Enter a registered email. 2. Submit the login form. | The email is accepted for the login attempt (remaining validation may depend on the password field). |
| TC03 | R2 | 1. Enter a registered email and correct password. 2. Submit. 3. Submit again after returning to the login page. | The correct password opens the Dashboard on each valid login attempt. |
| TC04 | R1, R5 | 1. Leave the email field empty. 2. Enter a password. 3. Submit. | A validation error is displayed for the empty email. |
| TC05 | R5 | 1. Leave both the email and password fields empty. 2. Submit. | The empty-email validation error is displayed. |
| TC06 | R1, R3 | 1. Enter a registered email. 2. Enter an incorrect password. 3. Submit. | Login fails and the account is not locked after the first attempt. |
| TC07 | R1, R3 | 1. Enter a registered email. 2. Enter an incorrect password. 3. Submit once. 4. Submit with another incorrect password. | Login fails on the second attempt and the account is not yet locked. |
| TC08 | R1, R3 | 1. Enter a registered email. 2. Submit with an incorrect password. 3. Repeat until the third incorrect attempt. | The account becomes temporarily locked after the third incorrect password attempt. |
| TC09 | R3 | 1. Enter an incorrect password twice for a registered email. 2. Submit a correct password on the next attempt. | The correct password opens the Dashboard and the account is not locked. |
| TC10 | R3 | 1. Enter a correct password, log in successfully, then log out. 2. Make two incorrect password attempts. 3. Make a third incorrect password attempt. | The third incorrect attempt locks the account temporarily. |
| TC11 | R3 | 1. Make three incorrect password attempts for a registered email. 2. Attempt a login while the account is locked. | The login is blocked because the account is temporarily locked. |
| TC12 | R4 | 1. Enter a password. 2. Activate the password visibility toggle. | The password becomes visible in the password field. |
| TC13 | R4 | 1. Enter a password. 2. Activate the visibility toggle. 3. Activate it again. | The password is masked again. |
| TC14 | R4 | 1. Enter a password containing mixed characters. 2. Toggle visibility on and off. | Toggling changes password visibility without changing or removing the entered password value. |
| TC15 | R1, R5 | 1. Enter an empty email. 2. Correct the email by entering a registered email. 3. Submit with the correct password. | The email validation error clears and the Dashboard opens if the password is correct. |

## Clarifying questions

- Is the login button disabled or should the validation error appear only after submission?
- Does one incorrect attempt against the wrong case or the wrong characters count the same way as a mismatched password?
- Which account or session should remain locked after the third attempt?
- Is the lock applied only to the email/account or also to the browser/IP/device?
- Which error messages should be shown for incorrect passwords and locked accounts?
- Whether a successful login resets the incorrect-attempt count.
- What behavior is required after the temporary lock expires.
- Whether an already locked account may attempt login with a correct password.
- What password characters and lengths are valid is unspecified.
- Email format validation, trimming, case handling, and normalization are unspecified.
- Whether the password toggle affects displayed data only or stored/submitted values.