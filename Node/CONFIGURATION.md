# WhatsApp Bot Configuration

## Environment Variables

Create a `.env` file in the Node directory with the following variables:

```bash
# Django API Configuration
DJANGO_API_URL=http://127.0.0.1:8000/api

# Bot Configuration
ENABLE_AUTO_PROCESSING=false
```

## Configuration Options

### DJANGO_API_URL
- **Default**: `http://127.0.0.1:8000/api`
- **Description**: URL of your Django API server
- **Example**: `http://localhost:8000/api` or `https://your-domain.com/api`

### ENABLE_AUTO_PROCESSING
- **Default**: `false`
- **Description**: Automatically process all messages (not just commands)
- **Values**: `true` or `false`

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   cd Node
   npm install
   ```

2. **Create Environment File**:
   ```bash
   # Create .env file
   echo "DJANGO_API_URL=http://127.0.0.1:8000/api" > .env
   echo "ENABLE_AUTO_PROCESSING=false" >> .env
   ```

3. **Start Django Server** (in another terminal):
   ```bash
   cd backend
   python manage.py runserver
   ```

4. **Start WhatsApp Bot**:
   ```bash
   cd Node
   npm start
   ```

## Available Commands

### /process <message>
Process a matrimonial message manually.

**Example**:
```
/process Name: Aisha Khan, Age: 25, Gender: Female, Education: BS Computer Science
```

### /help
Show available commands and usage examples.

### /status
Check if the Django API is accessible.

## Auto-Processing Mode

When `ENABLE_AUTO_PROCESSING=true`, the bot will automatically process all messages longer than 10 characters and extract profile information.

## Troubleshooting

### Connection Issues
- **Error**: "Django server not accessible"
  - **Solution**: Make sure Django server is running on the correct port
  - **Solution**: Check if `DJANGO_API_URL` is correct

### Authentication Issues
- **Error**: "Authentication failed"
  - **Solution**: Delete `.wwebjs_auth` folder and re-scan QR code
  - **Solution**: Make sure WhatsApp Web is not logged in elsewhere

### API Processing Issues
- **Error**: "API processing failed"
  - **Solution**: Check if OpenAI API key is configured in Django
  - **Solution**: Verify Django API endpoints are working

## Security Notes

1. **Never commit your .env file** to version control
2. **Keep your WhatsApp session secure**
3. **Monitor API usage** to avoid unexpected charges
4. **Use HTTPS** in production environments 