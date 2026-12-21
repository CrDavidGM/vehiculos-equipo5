#!/bin/sh
set -eu

envsubst '${API_UPSTREAM} ${APP_VERSION}' \
  < /etc/nginx/templates/default.conf.template \
  > /tmp/default.conf

exec nginx -c /etc/nginx/vehiculos.conf -g 'daemon off;'
