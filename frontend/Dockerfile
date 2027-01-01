FROM nginx:alpine AS builder
WORKDIR /app
COPY . .

FROM nginx:alpine
WORKDIR /app
COPY --from=builder /app/index.html /usr/share/nginx/html
COPY --from=builder /app/style.css  /usr/share/nginx/html
COPY --from=builder /app/script.js  /usr/share/nginx/html
COPY --from=builder /app/nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx","-g","daemon off;"]
 
