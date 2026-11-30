# pi_ep_screen

## Start the app when the Pi boots

The app is started by a systemd service. These steps assume that the project is already deployed to the Pi (`./copy_to_remote.sh`) and that the Pi user is `admin`. For another user, change `User` and the paths in the service file.

1. Stop a running copy of the app, from your computer. Otherwise the service fails with `GPIO busy`:

   ```bash
   ssh pizero2w 'pkill -INT -f "[m]ain.py"'
   ```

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
   Restart=on-failure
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
