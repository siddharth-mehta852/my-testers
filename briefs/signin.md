# Brief: sign in with the test account, then explore

Read AGENT_BRIEF.md first: its tools, rules and final report files all apply.
Only the start of the mission changes: do not create an account. Sign in with the
test account, then explore the app like your persona would, toward its `goal`.

## The test account

The account is in two environment variables, `TEST_EMAIL` and `TEST_PASSWORD`.
Never print, echo, read out or write their values anywhere: not in report.md,
not in findings.json, not in a command you show. Type them only through the
variable, so the value never appears in your commands:

- Android: `python3 scripts/android/type.py "$TEST_EMAIL"` and `python3 scripts/android/type.py "$TEST_PASSWORD"`
- iOS: `python3 scripts/ios/type.py "$TEST_EMAIL"` and `python3 scripts/ios/type.py "$TEST_PASSWORD"`

In the report, call them "the test e-mail" and "the test password". If either
variable is empty, say so in the report and stop: do not sign up instead.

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
