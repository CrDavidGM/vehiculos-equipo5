FROM nginxinc/nginx-unprivileged:1.28-alpine

ENV API_UPSTREAM=http://api:8000
ENV APP_VERSION=v1

COPY index.html /usr/share/nginx/html/index.html
COPY default.conf.template /etc/nginx/templates/default.conf.template

EXPOSE 8080
