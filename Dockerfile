FROM docker.io/library/python:3-slim AS build
WORKDIR /site
COPY . .
RUN python3 build.py

FROM docker.io/library/nginx:stable-alpine
COPY --from=build /site/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /site/dist /usr/share/nginx/html
EXPOSE 80
