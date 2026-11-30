"""Types the test account into the focused field without the value ever being in
the agent's command: python3 scripts/type_secret.py email|password
Reads TEST_EMAIL / TEST_PASSWORD (repo secrets) and hands the value to the
platform's type.py. The value is not printed, and it is kept out of the action
log, so it never reaches the trace or the reports."""
import os, subprocess, sys
from pathlib import Path

names = {"email": "TEST_EMAIL", "password": "TEST_PASSWORD"}
which = sys.argv[1] if len(sys.argv) > 1 else ""
if which not in names:
    sys.exit("usage: python3 scripts/type_secret.py email|password")
value = os.environ.get(names[which], "")
if not value:
    sys.exit(f"{names[which]} is not set: the test account secrets are missing. Report it and stop.")
platform = "ios" if os.environ.get("UDID") else "android"
env = {k: v for k, v in os.environ.items() if k != "ECR_ACTION_LOG"}
r = subprocess.run([sys.executable, str(Path(__file__).parent / platform / "type.py"), value],
                   env=env, capture_output=True, text=True)
out = (r.stdout + r.stderr).replace(value, "***")
print(f"typed the test {which}: check the field on the next screenshot" if r.returncode == 0 and "failed" not in out
      else f"typing the test {which} failed: {out[-300:]}")
