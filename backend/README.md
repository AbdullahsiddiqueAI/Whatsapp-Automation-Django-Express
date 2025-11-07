# Rishta Profile API

A Django REST Framework API for processing and managing rishta (marriage proposal) profiles.

## Features

- Process raw text messages and extract structured profile information
- Store and retrieve rishta profiles
- RESTful API endpoints using Django REST Framework
- Input validation and error handling

## Installation

### Quick Setup (Recommended)

```bash
python setup.py
```

### Manual Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Set up OpenAI API key:

```bash
python setup_api_key.py
```

3. Fix LangChain deprecation warnings:

```bash
pip install --upgrade langchain-openai langchain-core
```

4. Run migrations:

```bash
python manage.py migrate
```

5. Start the development server:

```bash
python manage.py runserver
```

6. Test the setup:

```bash
python check_setup.py
```

## API Key Configuration

**Important**: You need an OpenAI API key to use the AI features.

### Option 1: Interactive Setup

```bash
python setup_api_key.py
```

### Option 2: Manual Setup

1. Create a `.env` file in the backend directory
2. Add your OpenAI API key:

```bash
OPENAI_API_KEY=your_actual_api_key_here
```

For detailed configuration instructions, see [CONFIGURATION.md](CONFIGURATION.md).

## API Endpoints

### 1. API Information

- **URL**: `GET /api/`
- **Description**: Get API documentation and endpoint information
- **Response**: JSON with API details and available endpoints

### 2. Process Message

- **URL**: `POST /api/process/`
- **Description**: Process a message and extract profile information
- **Request Body**:

```json
{
  "content": "Raw text message to process"
}
```

- **Response**: JSON with extracted profile data

### 3. List Profiles

- **URL**: `GET /api/profiles/`
- **Description**: List all rishta profiles
- **Response**: JSON array of profile objects

### 4. Profile Detail

- **URL**: `GET /api/profiles/{id}/`
- **Description**: Get details of a specific profile
- **Response**: JSON object with profile details

## Usage Examples

### Using curl

1. Process a message:

```bash
curl -X POST http://127.0.0.1:8000/api/process/ \
  -H "Content-Type: application/json" \
  -d '{"content": "Name: Aisha Khan, Age: 25, Gender: Female"}'
```

2. List all profiles:

```bash
curl http://127.0.0.1:8000/api/profiles/
```

3. Get profile details:

```bash
curl http://127.0.0.1:8000/api/profiles/1/
```

### Using Python requests

```python
import requests

# Process a message
response = requests.post(
    "http://127.0.0.1:8000/api/process/",
    json={"content": "Name: Aisha Khan, Age: 25, Gender: Female"}
)
print(response.json())

# List profiles
response = requests.get("http://127.0.0.1:8000/api/profiles/")
print(response.json())
```

## Testing

Run the test script to verify all endpoints:

```bash
python test_api.py
```

## Model Structure

The `RishtaProfile` model includes the following fields:

- `gender`: Gender of the person
- `name`: Full name
- `age`: Age (optional)
- `marital_status`: Current marital status (optional)
- `height`: Height (optional)
- `caste`: Caste information (optional)
- `education`: Educational background (optional)
- `job`: Job/profession (optional)
- `location`: Location (optional)
- `sect`: Religious sect (optional)
- `family_info`: Family information (optional)
- `requirements`: Requirements for partner (optional)
- `phone`: Phone number (optional)
- `full_text`: Original raw text
- `created_at`: Timestamp of creation

## Error Handling

The API includes comprehensive error handling:

- **400 Bad Request**: Invalid input data
- **404 Not Found**: Profile not found
- **500 Internal Server Error**: Processing errors

All error responses include descriptive error messages in JSON format.
