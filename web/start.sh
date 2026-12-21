#!/bin/sh
set -eu

API_UPSTREAM="${API_URL:-${API_UPSTREAM:-http://api:8000}}"
export API_UPSTREAM="${API_UPSTREAM%/}"

envsubst '${API_UPSTREAM} ${APP_VERSION}' \
  < /etc/nginx/templates/default.conf.template \
  > /tmp/default.conf

exec nginx -c /etc/nginx/vehiculos.conf -g 'daemon off;'
