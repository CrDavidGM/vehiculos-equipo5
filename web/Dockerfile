FROM nginxinc/nginx-unprivileged:1.28-alpine

COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:1.1.0 /lambda-adapter /opt/extensions/lambda-adapter

ARG APP_VERSION=v1
ENV APP_VERSION=$APP_VERSION
ENV API_UPSTREAM=http://api:8000
ENV AWS_LWA_PORT=8080
ENV AWS_LWA_READINESS_CHECK_PATH=/health

COPY index.html /usr/share/nginx/html/index.html
COPY default.conf.template /etc/nginx/templates/default.conf.template
COPY nginx.conf /etc/nginx/vehiculos.conf
COPY --chmod=755 start.sh /usr/local/bin/start-vehiculos

EXPOSE 8080

ENTRYPOINT ["/usr/local/bin/start-vehiculos"]
