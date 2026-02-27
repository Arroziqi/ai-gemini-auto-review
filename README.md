# AI Service

This project is a FastAPI-based web service for analyzing product images and generating reviews using Google Gemini AI.

## Features

- Accepts a base64-encoded JPEG image via POST `/analyze`
- Uses Gemini AI to generate a JSON response with a rating (1-5) and a short review

## Requirements

- Python 3.11+
- Google Gemini API key

## Setup

1. Clone this repository.
2. Create a `.env` file with your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   GEMINI_MODEL=gemini-3-flash-preview
   ```
3. Install dependencies:
   ```fish
   pip install fastapi python-dotenv google-generativeai uvicorn
   ```

## Running the Service

Start the FastAPI server:

```fish
uvicorn main:app --reload
```

## API Usage

### POST /analyze

- **Request Body:**
  ```json
  {
    "imageBase64": "<base64-encoded-jpeg>"
  }
  ```
- **Response:**
  ```json
  {
    "success": true,
    "data": {
      "rating": 4,
      "review": "Great product, works as expected. Highly recommended."
    }
  }
  ```

## Demo Frontend

A demo frontend for this service is available at:
[https://github.com/Arroziqi/ai-camera-review-demo.git](https://github.com/Arroziqi/ai-camera-review-demo.git)

## License

MIT
