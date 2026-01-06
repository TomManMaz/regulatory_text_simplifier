# Regulatory Text Simplifier

A web application that simplifies complex regulatory and legal text into plain English using AI.

## Features

- Single-page web interface for text input
- AI-powered text simplification using OpenAI
- Clean, responsive UI
- Production-ready deployment configuration

## Tech Stack

- Django 5.0
- OpenAI API
- Gunicorn
- Nginx
- SQLite

## Installation

### Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Add your OPENAI_API_KEY to .env

# Run migrations
python manage.py migrate

# Start server
python manage.py runserver
```

Visit `http://localhost:8000`

### Production Deployment

The application includes configuration for deployment with Nginx and Gunicorn.

1. Set up a server (Ubuntu recommended)
2. Install Python 3.11+, Nginx
3. Create virtual environment and install dependencies
4. Configure environment variables
5. Set up Gunicorn service
6. Configure Nginx reverse proxy

## Configuration

Required environment variables:

- `OPENAI_API_KEY` - Your OpenAI API key

## Usage

1. Paste complex regulatory or legal text into the textarea
2. Click "Simplify with AI"
3. Review the simplified plain English version

## Project Structure

```
├── manage.py              # Django management
├── requirements.txt       # Python dependencies
├── verdea_demo/          # Project settings
│   ├── settings.py
│   └── urls.py
└── simplifier/           # Main application
    ├── views.py          # Application logic
    └── templates/        # HTML templates
```

## License

MIT
