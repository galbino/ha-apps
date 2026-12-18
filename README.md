# Vaultwarden for Home Assistant

Independent community app based on [hassio-addons/app-vaultwarden v0.28.3](https://github.com/hassio-addons/app-vaultwarden/tree/v0.28.3). See LICENSE.md.

Add https://github.com/galbino/ha-apps to the Home Assistant app store repositories. Configure TLS certificates before starting. For a fresh install, secure the admin panel and disable public signup after creating your account. Keep backups of the app and protect them as sensitive data.

GitHub Actions checks stable Vaultwarden releases daily at 10:17 UTC. It checks image platforms and runs an amd64 build and version check before changing the catalog. Home Assistant builds the selected version locally. Keep automatic updates off to review and install releases manually. Back up before each update.

A new repository means a different private data directory. Installing this app alone does not transfer an existing vault.
