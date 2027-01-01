"""Regista o IRC_NICK do .env na PTnet e ativa o vhost default. Corre: py registar_nick.py"""
import getpass, os, re, socket, ssl, subprocess, sys, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))
ENV = os.path.join(HERE, ".env")
text = open(ENV, encoding="utf-8").read()
cfg = dict(re.findall(r"(?m)^(\w+)=(.*?)\s*$", text))
nick = cfg["IRC_NICK"]
key = "IRC_PASSWORD_" + re.sub(r"[^A-Z0-9]", "_", nick.upper())     # o nome que o xena.py procura

subprocess.run(["powershell", "-NoProfile", "-Command",
    "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'run_xena\\.pyw' "
    "-and $_.Name -match 'python' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"])
time.sleep(5)

password = getpass.getpass("Password NOVA para %s: " % nick).strip()
email = input("Email (Enter = your-email@example.com): ").strip() or "your-email@example.com"
if not password or " " in password or "@" not in email:
    sys.exit("Password sem espacos e email valido, por favor.")

sock = ssl.create_default_context().wrap_socket(
    socket.create_connection((cfg.get("IRC_SERVER", "irc.ptnet.org"), int(cfg.get("IRC_PORT", 6697)))),
    server_hostname=cfg.get("IRC_SERVER", "irc.ptnet.org"))
ready = threading.Event()

def send(line):
    sock.sendall((line + "\r\n").encode("utf-8"))

def reader():
    for raw in sock.makefile("rb"):
        line = raw.decode("utf-8", "replace").rstrip()
        if line.startswith("PING"):
            send("PONG" + line[4:])
            continue
        parts = line.split(" ", 3)
        if len(parts) > 1 and parts[1] == "001":
            ready.set()
        if len(parts) > 1 and parts[1] == "433":
            print("Nick em uso. Fecha e tenta daqui a uns minutos.")
        if "NOTICE" in line or (len(parts) > 1 and parts[1] == "433"):
            print("  <", line.split(" :", 1)[-1])

threading.Thread(target=reader, daemon=True).start()
send("NICK " + nick)
send("USER %s 0 * :HexChat" % nick.lower())
if not ready.wait(60):
    sys.exit("Sem ligacao ao servidor.")

send("PRIVMSG NickServ :REGISTER %s %s" % (password, email))
time.sleep(5)
code = input("\nCodigo do email (so o codigo): ").split()
if not code:
    sys.exit("Sem codigo. O registo expira em 24h.")
send("PRIVMSG NickServ :CONFIRM " + code[-1])
time.sleep(5)
send("PRIVMSG HostServ :DEFAULT")
time.sleep(5)
vhost = input("\nVhost que o HostServ propos (Enter = %s.vhost): " % nick.lower()).strip() or nick.lower() + ".vhost"
send("PRIVMSG HostServ :DEFAULT " + vhost)
time.sleep(5)

if input("\nCorreu tudo bem nas respostas acima? (s/n): ").strip().lower() == "s":
    if re.search(rf"(?m)^{key}=", text):
        new = re.sub(rf"(?m)^{key}=.*$", lambda m: key + "=" + password, text)
    else:
        new = text.rstrip("\n") + "\n" + key + "=" + password + "\n"
    open(ENV, "w", encoding="utf-8").write(new)
    print(key + " guardada no .env.")
send("QUIT")
time.sleep(3)
pyw = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
subprocess.Popen([pyw, os.path.join(HERE, "run_xena.pyw")], cwd=HERE, creationflags=0x00000008)
print("Bot a arrancar outra vez.")
input("Enter para fechar.")
