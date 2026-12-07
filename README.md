# ChannelBot

A Telegram bot template built with **Python** and **Aiogram 3**.

ChannelBot provides a structured foundation for developing Telegram bots, with middleware, handlers, filters, keyboards, and environment-based configuration.

## Features

- Aiogram 3 asynchronous architecture
- Long polling
- Channel subscription verification
- Middleware support
- Admin notifications
- Default bot commands
- Environment-based configuration
- Photo, video, and document handling
- Docker and Docker Compose support
- Persistent media storage

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| Aiogram 3.24.0 | Telegram Bot framework |
| aiohttp | Asynchronous HTTP requests |
| environs | Environment configuration |
| Docker | Application containerization |
| Docker Compose | Container management |

## Project Structure

```text
channelBot/
├── data/               # Configuration
├── filters/            # Custom filters
├── handlers/           # Message and callback handlers
├── keyboards/          # Reply and inline keyboards
├── middlewares/        # Custom middlewares
├── states/             # FSM states
├── utils/               # Utility functions
├── media/
│   ├── photos/         # Downloaded photos
│   ├── videos/         # Downloaded videos
│   └── files/          # Downloaded documents
├── .env.example
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
├── app.py
├── loader.py
└── requirements.txt
```

## Requirements

- Python 3.14+
- Telegram Bot Token
- Docker and Docker Compose (for containerized deployment)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/ilhomjondevuz/channelBot.git

cd channelBot
```

### 2. Create a virtual environment

```bash
python3.14 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure environment variables

Create your `.env` file:

```bash
cp .env.example .env
```

Edit `.env` and provide your own credentials:

```dotenv
BOT_TOKEN=YOUR_BOT_TOKEN
ADMINS=YOUR_TELEGRAM_ID
ip=localhost
CHANNELS=@your_channel
IMGBB_API_KEY=YOUR_IMGBB_API_KEY
```

**Important:** Never commit your real `.env` file or expose your bot token publicly.

### 5. Run the bot

```bash
python app.py
```

## Docker Deployment

Docker is the recommended way to run the bot in a containerized environment.

### 1. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and enter your configuration.

### 2. Build and start

```bash
docker compose up -d --build
```

### 3. View logs

```bash
docker compose logs -f bot
```

### 4. Stop the bot

```bash
docker compose down
```

### 5. Restart the bot

```bash
docker compose restart bot
```

### 6. Update the application

```bash
git pull

docker compose up -d --build
```

### Media Persistence

Downloaded photos, videos, and documents are stored in the `/app/media` directory inside the container.

A Docker named volume is used to preserve these files when containers are recreated.

To remove containers and volumes:

```bash
docker compose down -v
```

**Warning:** The `-v` option also deletes the persistent media volume.

## Environment Variables

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Telegram bot token from BotFather |
| `ADMINS` | Comma-separated Telegram admin IDs |
| `ip` | Server IP address or hostname |
| `CHANNELS` | Comma-separated channel usernames or IDs |
| `IMGBB_API_KEY` | ImgBB API key (optional integration) |

## Development

The project uses a modular structure to keep bot functionality organized.

- `handlers/` — message and callback handlers
- `middlewares/` — request processing middleware
- `filters/` — custom message filters
- `keyboards/` — Telegram keyboards
- `states/` — FSM state definitions
- `utils/` — reusable helper functions
- `data/` — application configuration

## Author

**Ilhomjon**

GitHub: [@ilhomjondevuz](https://github.com/ilhomjondevuz)

Repository: [channelBot](https://github.com/ilhomjondevuz/channelBot)

## License

This project is available under the MIT License.