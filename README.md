# WiFi_Cracker-sim


A small pair of demos that show, very concretely, how fast a short password can be brute-forced once its hash is known. You type a password in, it gets hashed with SHA-256 locally, and the tool tries every combination of characters until it finds a match (or gives up at a length limit).

There are two versions here:

- **`crack_sim.py`** — a CLI version in Python. Prompts for a password (hidden input via `getpass`), hashes it with SHA-256, then brute-forces it back using multiple CPU cores.
- **`crack.html`** — a self-contained browser version with a small terminal-style UI. Hashes the password with an in-browser JS implementation of SHA-256 and brute-forces it using Web Workers, with a live progress log.

Both work the same way conceptually: **hash → brute force → report time taken (or "not found").** Neither one touches a network, a real account, a Wi-Fi network, or anyone else's data — they only ever attack a hash of a password you just typed into the same program.

## Why this exists

It's a hands-on way to feel *why* short, simple passwords are weak: a 4–5 character alphanumeric password can fall in seconds on ordinary hardware, while adding length and character variety changes that dramatically. Seeing the counter tick through `62^n` possibilities is a better teacher than being told "use a longer password."

## How it works

1. You enter a password.
2. It's hashed with SHA-256 (the same algorithm, unsalted — intentionally, so the demo is fast and reproducible).
3. The program brute-forces candidates from a charset of `a–z A–Z 0–9`, starting at length 1 and working up to a configurable max length, stopping as soon as it finds a match.
4. It reports the password found and how long the search took.

## Usage

### Python (CLI)

```bash
python3 crack_sim.py
```

You'll be prompted for a password (input is hidden). It searches up to `MAX_LEN` characters (5 by default — edit the constant at the top of the file to raise it) using all available CPU cores via `multiprocessing`.

### Browser version

Just open `crack.html` in any modern browser — no server or build step needed. Type a password, pick a max search length from the dropdown, and hit **search**. It spreads the work across Web Workers (up to 8, based on your CPU) and shows live progress per length.

## Limitations / notes

- Only brute-forces an **unsalted SHA-256** hash of a password you enter yourself — it has no way to attack a real login, a Wi-Fi handshake, or any hash it didn't just compute locally.
- Charset is fixed at letters + digits (62 characters); no symbols.
- Runtime grows exponentially with length (`62^n` candidates), so anything past ~6–7 characters on this charset will take a very long time on a single machine — that growth curve is the whole point.
- This is a learning toy, not a security research or auditing tool, and isn't built for that use.

## License

Add a license of your choosing (MIT is a common pick for small demos like this).
