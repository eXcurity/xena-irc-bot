"""Runs Xena in the background (no window). Started from the Windows Startup folder.
Output goes to xena.out.log next to this file. Only one copy can run at a time."""
import os, runpy, socket, sys, time, traceback

from xena import BOT_ENABLED

if not BOT_ENABLED:
    sys.exit(0)

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

# single instance: holding this local port means another Xena is already running
lock = socket.socket()
try:
    lock.bind(("127.0.0.1", 48631))
except OSError:
    sys.exit(0)

log_path = os.path.join(HERE, "xena.out.log")
if os.path.exists(log_path) and os.path.getsize(log_path) > 5_000_000:   # keep the log small
    os.replace(log_path, log_path + ".old")
sys.stdout = sys.stderr = open(log_path, "a", encoding="utf-8", buffering=1)
print(f"\n===== Xena a arrancar {time.strftime('%Y-%m-%d %H:%M:%S')} =====")

time.sleep(20)   # let the network come up after login
while True:
    try:
        runpy.run_path(os.path.join(HERE, "xena.py"), run_name="__main__")
    except SystemExit as e:
        print("!! Xena saiu:", e)
    except Exception:
        traceback.print_exc()
    time.sleep(30)   # crashed or exited: start again
