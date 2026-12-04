# syntax=docker/dockerfile:1
FROM golang:1.27-trixie@sha256:0265811751813d84b20ece57dc7af6c2f9832595c5e8dc3d138f05aca9f9bf28 AS core
ARG CORE_COMMIT=0880b4d378f347ab16e54ec677ff50d803f37d62
ARG CORE_TREE=083ecc3cf413b6333ffe47c2b0ce1d91ce84a259
WORKDIR /core
RUN git init && git remote add origin https://github.com/cometbft/cometbft.git && git fetch --depth 1 origin "$CORE_COMMIT" && git checkout --detach FETCH_HEAD && test "$(git rev-parse HEAD^{tree})" = "$CORE_TREE"
RUN --mount=type=cache,target=/go/pkg/mod --mount=type=cache,target=/root/.cache/go-build CGO_ENABLED=0 go build -trimpath -o /out/cometbft ./cmd/cometbft
FROM golang:1.27-trixie@sha256:0265811751813d84b20ece57dc7af6c2f9832595c5e8dc3d138f05aca9f9bf28 AS app
WORKDIR /src
COPY app/go.mod app/go.sum ./
RUN --mount=type=cache,target=/go/pkg/mod go mod download && go mod verify
COPY app/ ./
RUN --mount=type=cache,target=/go/pkg/mod --mount=type=cache,target=/root/.cache/go-build go test ./... && go vet ./... && CGO_ENABLED=0 go build -trimpath -o /out/ ./cmd/...
FROM debian:trixie-slim@sha256:8aa5a7bf5a1955bddbe7d74fcdd0b91ab30e74362a8b73af672b0481b35b44a0
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl && rm -rf /var/lib/apt/lists/*
COPY --from=core /out/cometbft /usr/local/bin/cometbft
COPY --from=core /core/LICENSE /licenses/CometBFT-LICENSE
COPY --from=core /core/NOTICE /licenses/CometBFT-NOTICE
COPY --from=app /out/ /usr/local/bin/
COPY LICENSE /licenses/NextLedger-LICENSE
COPY deploy/local/start.sh /usr/local/bin/start-nextledger
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=5s --timeout=4s --start-period=30s --retries=12 CMD curl -fsS http://127.0.0.1:8080/health || exit 1
ENTRYPOINT ["/bin/bash", "/usr/local/bin/start-nextledger"]
