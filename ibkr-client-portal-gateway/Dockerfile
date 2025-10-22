FROM eclipse-temurin:21-jre

ARG DOWNLOAD_URL=https://download2.interactivebrokers.com/portal/clientportal.beta.gw.zip
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y --no-install-recommends python3 python3-pip curl unzip && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN pip3 install --no-cache-dir playwright --break-system-packages && \
    playwright install --with-deps chromium

WORKDIR /app

RUN curl -L -o gateway.zip "$DOWNLOAD_URL" && \
    unzip gateway.zip -d gateway && \
    rm gateway.zip && \
    rm -rf gateway/doc && \
	rm -rf gateway/bin && \
    find gateway/root -type f ! -name 'vertx.jks' -delete

COPY root/conf.yaml gateway/root/conf.yaml
COPY root/logback.xml gateway/root/logback.xml
COPY login.py .
COPY run.sh .
COPY entrypoint.sh .
RUN chmod +x run.sh entrypoint.sh

EXPOSE 5000

ENTRYPOINT ["./entrypoint.sh"]

HEALTHCHECK --interval=30s --timeout=10s --start-period=60s \
CMD curl --fail --silent --insecure https://localhost:5000/v1/api/tickle > /dev/null || exit 1
