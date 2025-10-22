# IBKR Client Portal Gateway (Docker)

Lightweight Docker setup to run the [IBKR Client Portal Gateway](https://www.interactivebrokers.com/campus/ibkr-api-page/cpapi-v1/#cpgw) in a containerized environment. This repository packages scripts and configuration to run the gateway image, handle login automation, and expose the web UI and APIs for local development or deployment.

It provides an easily reproducible environment using the included Dockerfile and docker-compose configuration.

## Features

- Containerized IBKR Client Portal Gateway
- Automated login helper script
- Configurable via `root/conf.yaml` and `.env` files
- Docker and docker-compose friendly

## Getting Started

1. Copy the `.env.example` to `.env` and fill in your IBKR credentials and settings.
2. Run with `docker-compose` to automatically download files, build and start the container:

```powershell
docker-compose up
```

## Configuration

Edit `ibkr-client-portal-gateway/root/conf.yaml` if needed. Default settings, which remove the demo webapp and restrict access to localhost, should work for most use cases.

If you want to change the listening port, do not modify the `listenPort` in `conf.yaml`. Instead, change the port mapping in the `docker-compose.yml` file.

## Contributing

Contributions are welcome! Please open an issue if you have suggestions, bug reports, or feature requests.

## Security

Do not commit your IBKR credentials! Even though the `.env` file is ignored by git, it should only be used for local development. For production deployments, use environment variables or Docker secrets.

## License

This project is licensed under the MIT License — see `LICENSE`.
