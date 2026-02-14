# HBDB Banking Bot

A Streamlit-based banking chatbot powered by Mistral AI that answers customer questions based on your banking FAQ database.

## Features

- 🤖 AI-powered responses using Mistral AI (mistral-large-latest)
- 💬 Chat interface for customer interactions
- 📚 FAQ database integration from CSV
- 🏦 Banking-specific knowledge base
- 📱 Responsive web interface

## Requirements

- Python 3.8+
- Mistral AI API Key

## Installation

### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configuration
Update the API key in `banking_bot.py` or create a `.env` file:
```bash
cp .env.example .env
# Edit .env with your Mistral AI API key
```

## Usage

Run the Streamlit application:
```bash
streamlit run banking_bot.py
```

The bot will open in your default browser at: **http://localhost:8501**

## File Structure

```
banknew/
├── banking_bot.py                      # Main Streamlit application
├── requirements.txt                    # Python dependencies
├── .env.example                        # Environment variables template
├── README.md                           # This file
└── hbdb_banking_faqs (2) (1).csv      # FAQ database
```

## Configuration

### Mistral AI API Key
Replace the `api_key` in `banking_bot.py` with your Mistral AI API key, or set it in environment variables.

### FAQ Database
The bot uses the FAQ CSV file with the following columns:
- **Question**: Customer question
- **Answer**: Banking answer/response

## Commands

- `streamlit run banking_bot.py` - Start the bot
- `Ctrl+C` - Stop the bot
- `streamlit config show` - Show Streamlit configuration

## Troubleshooting

**Port already in use:**
```bash
streamlit run banking_bot.py --server.port 8502
```

**API Key errors:**
Ensure your Mistral AI API key is valid and has proper permissions.

## License

This project uses Mistral AI API. Please refer to Mistral's terms of service.
