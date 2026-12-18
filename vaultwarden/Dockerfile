ARG BUILD_FROM=ghcr.io/hassio-addons/debian-base:9.5.0
###############################################################################
# Get prebuilt containers from Vaultwarden
###############################################################################
FROM "vaultwarden/server:1.37.5" AS vaultwarden

###############################################################################
# Build the actual app.
###############################################################################
# hadolint ignore=DL3006
FROM ${BUILD_FROM}

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

# Get the Vaultwarden from official images
COPY --from=vaultwarden /vaultwarden /opt/vaultwarden
COPY --from=vaultwarden /web-vault /opt/web-vault

# add Nginx
# hadolint ignore=DL3009
RUN \
    apt-get update \
    \
    && apt-get install -y --no-install-recommends \
        libmariadb-dev-compat \
        libpq5 \
        nginx \
        sqlite3 \
    && apt-get clean \
    && rm -f -r \
        /etc/nginx \
    \
    && mkdir -p /var/log/nginx \
    && touch /var/log/nginx/error.log

# Copy root filesystem
COPY rootfs /

ARG BUILD_VERSION
ARG BUILD_ARCH
LABEL io.hass.type="addon" io.hass.version="${BUILD_VERSION}" io.hass.arch="${BUILD_ARCH}" org.opencontainers.image.source="https://github.com/galbino/ha-apps"
COPY migrate /migrate
ENTRYPOINT ["/bin/bash", "/migrate"]
