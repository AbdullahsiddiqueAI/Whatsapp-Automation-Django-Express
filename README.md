# WhatsApp Rishta Bot

A complete WhatsApp bot system for processing and managing matrimonial (rishta) profiles using AI. The system consists of a Django REST API backend and a Node.js WhatsApp bot frontend.

## 🚀 Features

- **WhatsApp Integration**: Connect to WhatsApp Web and process messages
- **AI-Powered Profile Extraction**: Extract structured profile data from raw text using OpenAI GPT
- **RESTful API**: Django REST Framework API for profile management
- **Command System**: Interactive commands for manual processing
- **Auto-Processing**: Optional automatic processing of all messages
- **Profile Storage**: Database storage with full CRUD operations
- **Error Handling**: Comprehensive error handling and validation

## 🏗️ Architecture

```
┌─────────────────┐    HTTP API    ┌─────────────────┐
│   WhatsApp Bot  │ ──────────────▶│  Django API     │
│   (Node.js)     │                │  (Python)       │
│                 │ ◀──────────────│                 │
└─────────────────┘    JSON        └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   SQLite DB     │
                       │  (Profiles)     │
                       └─────────────────┘
```

## 📋 Prerequisites

- **Python 3.8+**
- **Node.js 16+**
- **npm** (comes with Node.js)
- **OpenAI API Key** (for AI processing)

## 🛠️ Installation

### Quick Start (Recommended)

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd whatsapp-rishta-bot
   ```

2. **Run the startup script**:
   ```bash
   python start_servers.py
   ```

The startup script will:
- Check dependencies
- Install required packages
- Create configuration files
- Start both Django and Node.js servers

### Manual Installation

#### Backend (Django)

1. **Install Python dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Set up OpenAI API key**:
   ```bash
   echo "OPENAI_API_KEY=your_api_key_here" > .env
   ```

3. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

4. **Start Django server**:
   ```bash
   python manage.py runserver
   ```

#### Frontend (Node.js)

1. **Install Node.js dependencies**:
   ```bash
   cd Node
   npm install
   ```

2. **Create environment file**:
   ```bash
   echo "DJANGO_API_URL=http://127.0.0.1:8000/api" > .env
   echo "ENABLE_AUTO_PROCESSING=false" >> .env
   ```

3. **Start WhatsApp bot**:
   ```bash
   npm start
   ```

## 🔧 Configuration

### Django Backend

Create `backend/.env`:
```bash
OPENAI_API_KEY=your_openai_api_key_here
SECRET_KEY=your_django_secret_key
DEBUG=True
```

### Node.js Bot

Create `Node/.env`:
```bash
DJANGO_API_URL=http://127.0.0.1:8000/api
ENABLE_AUTO_PROCESSING=false
```

## 📱 Usage

### WhatsApp Commands

Once connected to WhatsApp, use these commands:

- **`/process <message>`** - Process a matrimonial message manually
- **`/help`** - Show available commands
- **`/status`** - Check API connection status

### Examples

```
/process Name: Aisha Khan, Age: 25, Gender: Female, Education: BS Computer Science, Job: Software Engineer, Location: Karachi
```

### Auto-Processing

Enable auto-processing by setting `ENABLE_AUTO_PROCESSING=true` in `Node/.env`. The bot will automatically process all messages longer than 10 characters.

## 🔌 API Endpoints

### Django REST API

- **`GET /api/`** - API documentation
- **`POST /api/process/`** - Process message and extract profile
- **`GET /api/profiles/`** - List all profiles
- **`GET /api/profiles/{id}/`** - Get specific profile

### Example API Usage

```bash
# Process a message
curl -X POST http://127.0.0.1:8000/api/process/ \
  -H "Content-Type: application/json" \
  -d '{"content": "Name: Aisha Khan, Age: 25, Gender: Female"}'

# List profiles
curl http://127.0.0.1:8000/api/profiles/
```

## 🗄️ Database Schema

### RishtaProfile Model

- `gender` - Gender of the person
- `name` - Full name
- `age` - Age (optional)
- `marital_status` - Current marital status (optional)
- `height` - Height (optional)
- `caste` - Caste information (optional)
- `education` - Educational background (optional)
- `job` - Job/profession (optional)
- `location` - Location (optional)
- `sect` - Religious sect (optional)
- `family_info` - Family information (optional)
- `requirements` - Requirements for partner (optional)
- `phone` - Phone number (optional)
- `full_text` - Original raw text
- `created_at` - Timestamp of creation

## 🧪 Testing

### Test Django API

```bash
cd backend
python test_api.py
```

### Test Basic API (no API key required)

```bash
cd backend
python test_basic_api.py
```

### Test Node.js Bot

```bash
cd Node
npm test
```

## 🔍 Troubleshooting

### Common Issues

1. **WhatsApp Authentication Failed**
   - Delete `.wwebjs_auth` folder and re-scan QR code
   - Make sure WhatsApp Web is not logged in elsewhere

2. **Django Server Not Accessible**
   - Check if Django server is running on correct port
   - Verify `DJANGO_API_URL` in Node.js configuration

3. **OpenAI API Errors**
   - Verify API key is correct and has sufficient credits
   - Check API key format (should start with `sk-`)

4. **Node.js Dependencies**
   - Run `npm install` in Node directory
   - Check Node.js version (requires 16+)

### Logs

- **Django logs**: Check terminal running Django server
- **Node.js logs**: Check terminal running WhatsApp bot
- **WhatsApp Web logs**: Check `.wwebjs_auth` folder

## 🔒 Security

- Never commit `.env` files to version control
- Keep your OpenAI API key secure
- Use HTTPS in production environments
- Monitor API usage to avoid unexpected charges

## 📈 Production Deployment

### Django Backend

1. Set `DEBUG=False` in production
2. Use a production database (PostgreSQL, MySQL)
3. Configure proper CORS settings
4. Use environment variables for sensitive data
5. Set up proper logging

### Node.js Bot

1. Use PM2 or similar process manager
2. Set up proper error monitoring
3. Configure SSL/TLS for secure connections
4. Use environment variables for configuration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the ISC License.

## 🆘 Support

For support and questions:
- Check the troubleshooting section
- Review the configuration guides
- Open an issue on GitHub

## 🎯 Roadmap

- [ ] Web dashboard for profile management
- [ ] Advanced filtering and search
- [ ] Image processing for profile photos
- [ ] Multi-language support
- [ ] Telegram bot integration
- [ ] Email notifications
- [ ] Advanced AI features 