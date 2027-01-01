# Xena IRC Bot

Xena is a conversational IRC bot written in Python with no third-party dependencies. She uses an OpenRouter LLM to chat in informal European Portuguese, connecting over TLS and authenticating with SASL (with NickServ fallback). Each channel has its own persistent memory and conversation logs in `logs/xena/`.

The default persona contains profanity and adult humor. Customize `SYSTEM_PROMPT` in `xena.py` for your channel.

## Configuration

Copy `.env.example` to `.env` and set your IRC channel, NickServ password, owner nickname, and OpenRouter API key:

```sh
cp .env.example .env
```

Set `IRC_BOT_ENABLED=1` to enable the bot and `IRC_AUTO_JOIN=1` to join the configured channel automatically. Each nickname has its own IRC password variable: for `Xena`, use `IRC_PASSWORD_XENA`. Existing environment variables take precedence over values in `.env`.

On Windows, `py registar_nick.py` registers the configured nickname on PTnet. It stops any running Xena instance and restarts it after registration.

Optionally, create `nick_genders.json` next to `xena.py` to define custom nickname genders, for example `{"alice": "F", "bruno": "M"}`. Use lowercase nicknames. If the file is missing or invalid, no custom gender mapping is used. This file is ignored by Git.

## Run

In the foreground, on Windows or Linux:

```sh
python xena.py
```

### Windows background launcher

```powershell
pythonw.exe run_xena.pyw
```

`run_xena.pyw` waits 20 seconds on startup, writes output to `xena.out.log`, prevents duplicate instances, and restarts the bot after a crash.

### Linux systemd

Copy the repository to a Debian or Ubuntu server, create its `.env`, and run:

```sh
sudo sh deploy/setup.sh
```

This installs and starts the `xena.service` systemd service under `/opt/xena`. View logs with `journalctl -u xena -f`. See [deploy/DEPLOY.md](deploy/DEPLOY.md) for migration and update instructions.

## Tests

```sh
python -m unittest test_xena
```

## Privacy

Keep `.env`, memory files, and logs out of version control. Conversation context and channel memory are sent to OpenRouter to generate replies and update memory.
