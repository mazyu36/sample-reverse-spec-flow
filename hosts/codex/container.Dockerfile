FROM ubuntu:24.04
RUN apt-get update \
    && apt-get install -y --no-install-recommends bsdextrautils ca-certificates git python3 ripgrep universal-ctags \
    && rm -rf /var/lib/apt/lists/*
USER ubuntu
ENV HOME=/home/me
