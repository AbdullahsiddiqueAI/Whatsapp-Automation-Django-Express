from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
import os
import json
import re
from django.conf import settings


def extract_profile(text: str) -> dict:
    # Check if API key is properly configured
    api_key = settings.OPENAI_API_KEY
    if not api_key or api_key == "your_key_here":
        return {
            "error": "OpenAI API key not configured. Please set OPENAI_API_KEY in your .env file"
        }

    # Initialize LLM with proper API key
    llm = ChatOpenAI(api_key=api_key, model_name="gpt-4o-mini")

    prompt = f"""
    Extract the following fields from this WhatsApp matrimonial message and return as valid JSON:
    - gender, name, age, caste, marital_status, height, education, job, location, sect, family_info, requirements, phone

    Raw Message:
    \"\"\"{text}\"\"\"
    
    Return only valid JSON without any additional text or formatting.
    If a field is not found, use null for that field.
    Example format:
    {{
        "gender": "Female",
        "name": "Aisha Khan",
        "age": "25",
        "caste": null,
        "marital_status": "Single",
        "height": "5'4\"",
        "education": "BS Computer Science",
        "job": "Software Engineer",
        "location": "Karachi",
        "sect": null,
        "family_info": null,
        "requirements": null,
        "phone": null
    }}
    """

    try:
        # Use invoke method instead of deprecated __call__
        response = llm.invoke([HumanMessage(content=prompt)])

        # Check if response is empty or whitespace
        if not response.content or not response.content.strip():
            return {"error": "AI returned empty response"}

        # Clean the response content
        content = response.content.strip()

        # Try to extract JSON if there's extra text
        json_match = re.search(r"\{.*\}", content, re.DOTALL)
        if json_match:
            content = json_match.group(0)

        # Parse JSON safely
        parsed_data = json.loads(content)

        # Validate that we have a dictionary
        if not isinstance(parsed_data, dict):
            return {"error": "AI response is not a valid JSON object"}

        # Ensure all required fields exist with fallback values
        required_fields = [
            "gender",
            "name",
            "age",
            "caste",
            "marital_status",
            "height",
            "education",
            "job",
            "location",
            "sect",
            "family_info",
            "requirements",
            "phone",
        ]

        for field in required_fields:
            if field not in parsed_data:
                parsed_data[field] = None

        return parsed_data

    except json.JSONDecodeError as e:
        # Try to provide a fallback extraction
        print(f"JSON parsing failed: {e}")
        print(
            f"Raw response: {response.content if 'response' in locals() else 'No response'}"
        )

        # Fallback: try to extract basic information using regex
        fallback_data = extract_fallback_data(text)
        if fallback_data:
            return fallback_data

        return {"error": f"Failed to parse AI response as JSON: {str(e)}"}
    except Exception as e:
        return {"error": f"AI processing failed: {str(e)}"}


def extract_fallback_data(text: str) -> dict:
    """Fallback extraction using regex patterns when AI fails"""
    try:
        data = {
            "gender": None,
            "name": None,
            "age": None,
            "caste": None,
            "marital_status": None,
            "height": None,
            "education": None,
            "job": None,
            "location": None,
            "sect": None,
            "family_info": None,
            "requirements": None,
            "phone": None,
        }

        # Basic regex patterns for common fields
        patterns = {
            "name": r"(?:name|naam)[:\s]*([a-zA-Z\s]+)",
            "age": r"(?:age|umar)[:\s]*(\d+)",
            "gender": r"(?:gender|jins)[:\s]*(male|female|m|f)",
            "location": r"(?:location|city|shahar)[:\s]*([a-zA-Z\s]+)",
            "education": r"(?:education|qualification|degree)[:\s]*([a-zA-Z\s]+)",
            "job": r"(?:job|profession|occupation)[:\s]*([a-zA-Z\s]+)",
            "phone": r"(?:phone|mobile|contact)[:\s]*(\d+)",
        }

        text_lower = text.lower()

        for field, pattern in patterns.items():
            match = re.search(pattern, text_lower, re.IGNORECASE)
            if match:
                data[field] = match.group(1).strip()

        # If we found any data, return it
        if any(data.values()):
            return data

        return None

    except Exception as e:
        print(f"Fallback extraction failed: {e}")
        return None
