# pi_ep_screen

Shows English phrases, each with an explanation and a usage example, on a Waveshare 2.13" e-paper display on a Raspberry Pi. It is two apps in separate folders:

| Folder | Runs on | What it does |
|---|---|---|
| `phrases_computing/` | your computer | Draws every screen (each example of each phrase) and stores them in SQLite |
| `ep_screen/` | the Pi | Picks a random screen from the SQLite file and shows it, then waits `rotation_seconds` |

The only thing they share is the SQLite file `ep_screen/screens.db`.

## phrases_computing

It reads the phrases from `phrases_computing/resources/phrases.yml` (each has a phrase, a type, an explanation and exactly three examples), draws every example as a screen with the phrase's picture, and writes everything to `ep_screen/screens.db`. All 200 phrases (600 screens) take about 2 seconds. Each run builds the database from scratch (new UUIDs) in a temporary file and replaces the old one only when every screen is drawn, so a drawing error leaves the old database untouched.

The database has three tables:

| Table | Columns |
|---|---|
| `phrases` | `id` (UUID v4, primary key), `text`, `description` |
| `examples` | `id` (UUID v4, primary key), `phrase_id` (foreign key to `phrases`), `text` |
| `screens` | `phrase_id`, `example_id` (together the primary key, foreign keys), `black` and `red` (BLOBs of exactly 4000 bytes: the panel's buffers for each ink) |

All tables are `WITHOUT ROWID`.

### Start it

Run on your computer (not on the Pi), from the project folder:

```bash
cd phrases_computing
uv sync          # first time only: installs Pillow and PyYAML
uv run main.py   # writes ../ep_screen/screens.db
```

To write the database somewhere else, pass its path: `uv run main.py /path/to/screens.db`.

Run it again after changing the phrases (`resources/phrases.yml`), the pictures (`scenes/`), the fonts or the layout (`configuration.cfg`). Then put the new database on the Pi:

```bash
cd ..
./copy_to_remote.sh && ssh pizero2w 'sudo systemctl restart ep-screen'
```

Without the autostart service (see below), use `./run_remote.sh` to deploy and run the app in the foreground. The Pi only reads the database, so it must be restarted to show the new one.

## ep_screen (on the Pi)

`./copy_to_remote.sh` copies the `ep_screen/` folder, including `screens.db`, to `~/waveshare/pi_ep_screen` on the Pi. To run it by hand there: `uv run main.py`. The settings are in `ep_screen/configuration.cfg` (`rotation_seconds`).

## Start ep_screen when the Pi boots

The app is started by a systemd service. These steps assume that `ep_screen/` is already deployed to the Pi (`./copy_to_remote.sh`) and that the Pi user is `admin`. For another user, change `User` and the paths in the service file.

1. Stop a copy of the app started with `./run_remote.sh`, from your computer. Otherwise the service fails with `GPIO busy`:

   ```bash
   ssh pizero2w 'pkill -INT -f "[m]ain.py"'
   ```

   This is only for a copy started by hand. Once the service is installed, `pkill` does not stop it: `Restart=always` starts it again 10 seconds later. Stop the service with `sudo systemctl stop ep-screen` instead.

2. Log in to the Pi with `ssh pizero2w`, then create the service file:

   ```bash
   sudo tee /etc/systemd/system/ep-screen.service > /dev/null <<'EOF'
   [Unit]
   Description=English phrases e-paper screen

   [Service]
   User=admin
   WorkingDirectory=/home/admin/waveshare/pi_ep_screen
   ExecStart=/home/admin/waveshare/pi_ep_screen/.venv/bin/python main.py
   # Same as Ctrl-C, so the app releases the display
   KillSignal=SIGINT
   Restart=always
   RestartSec=10

   [Install]
   WantedBy=multi-user.target
   EOF
   ```

3. Enable the service and start it:

   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable --now ep-screen
   ```

4. Check it, then run `sudo reboot` to confirm that it starts by itself:

   ```bash
   systemctl status ep-screen
   journalctl -u ep-screen -f      # live logs
   ```

The service runs the virtualenv's Python directly, so startup doesn't depend on `uv` or the network.

### Deploy changes while the service is enabled

While the service is running, `./run_remote.sh` fails with `GPIO busy`. Deploy and restart the service instead:

```bash
./copy_to_remote.sh && ssh pizero2w 'sudo systemctl restart ep-screen'
```

### Turn autostart off

Run on the Pi:

```bash
sudo systemctl disable --now ep-screen
```
