# Brief: sign in with the test account, then explore

Read AGENT_BRIEF.md first: its tools, rules and final report files all apply.
Only the start of the mission changes: do not create an account. Sign in with the
test account, then explore the app like your persona would, toward its `goal`.

## The test account

The account is kept in repo secrets that you never see. To type it, tap the
field first, then run exactly (same on Android and iOS):

- `python3 scripts/type_secret.py email`
- `python3 scripts/type_secret.py password`

Do not try to read, print or echo the values, and do not use `$TEST_...`
variables in commands. In the report, call them "the test e-mail" and "the test
password". If the script says a secret is missing, report it and stop: do not
sign up instead.

## Screens that block screenshots

Login and wallet screens often block screenshots. `screen.py` then says
SECURE SCREEN and saves a black image: that is expected, not a bug to report as
major. Work from the element list it prints (each field and button with its
position): tap the e-mail field, type, tap the password field, type, tap the
button. Take a screenshot after each step to read the element list again, and
check from it that the fields are filled (the e-mail text, a masked password).

## Steps

1. Find the way to sign in to an existing account (Sign in, Log in, Already have
   an account...). Take the e-mail route, not Google or Apple.
2. Tick any agreements the screen requires, enter the test e-mail and password, continue.
3. If the app asks for a one-time code (e-mail, SMS, authenticator), a passkey or
   a device approval you cannot get, stop there: report the screen and what it asks for.
4. Once signed in, explore the main features your persona would use. Look, open
   and go back, but never confirm anything that moves money, buys, sends, swaps,
   withdraws or changes security settings (2FA, passcode, password, delete account).
   Stop at the confirmation screen and report what you saw.
5. Report sign-in problems first (errors, no feedback, slow steps), then what you
   found inside the app, with screenshot numbers, as AGENT_BRIEF.md says.
