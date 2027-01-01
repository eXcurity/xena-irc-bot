# Xena 24/7 on a server

Xena is one Python file with no extra packages. Any small Linux server (Ubuntu or Debian) works:
Oracle Cloud Always Free, Hetzner CX22 (~€4/month), a Raspberry Pi, etc.

## 1. Get a server
Create an **Ubuntu 24.04** server and note its **IP address**. You log in with `ssh root@IP`
(or `ssh ubuntu@IP` on Oracle; then put `sudo` in front of the commands below).

## 2. Stop Xena on your PC
Close the Xena terminal on your PC. If two copies run at once, they fight over the nick.

## 3. Copy the files
In PowerShell, from the folder that contains `xena.py`:

```
scp -r xena.py .env memory.json logs deploy root@IP:~/xena/
```

## 4. Install and start
```
ssh root@IP
sh ~/xena/deploy/setup.sh
```

That's it. She connects, identifies to NickServ and joins #meuqueridomanicómio. From now on she:
- starts by herself when the server boots
- restarts by herself 15s after any crash
- reconnects by herself if the IRC connection drops

## Daily use (on the server)

| What | Command |
|---|---|
| Watch her live | `journalctl -u xena -f` |
| Restart | `systemctl restart xena` |
| Stop / start | `systemctl stop xena` / `systemctl start xena` |
| Is she running? | `systemctl status xena` |

## Updating her later
Copy the new `xena.py` (or `.env`) and restart:

```
scp xena.py root@IP:/opt/xena/
ssh root@IP "chown xena:xena /opt/xena/xena.py && systemctl restart xena"
```

Each channel keeps its own memory and transcripts under `/opt/xena/logs/xena/`. Earlier shared notes and transcripts stay archived because their original channel was never recorded.
Don't copy the old ones from your PC over them, or she forgets what she learned there.

## Op after restarts
She isn't on ChanServ's access list, so she may lose op whenever she reconnects. Add her once
from the founder account so ChanServ gives op back automatically:

```
/msg ChanServ ACCESS #meuqueridomanicómio ADD Xena 5
```
