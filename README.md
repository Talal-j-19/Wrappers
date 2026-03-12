# Grok API Wrapper

A FastAPI wrapper for calling Grok 4.1 from OpenRouter.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set your OpenRouter API key as an environment variable:
   ```bash
   export OPENROUTER_API_KEY=your_api_key_here
   ```

## Running the Server

Run the FastAPI server with:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Usage

### POST /chat

Send a chat request to Grok 4.1.

**Request Body:**
```json
{
  "messages": [
    {
      "role": "user",
      "content": "How many r's are in the word 'strawberry'?",
      "reasoning_details": null
    }
  ],
  "enable_reasoning": true
}
```

**Response:**
```json
{
  "content": "Assistant's response",
  "reasoning_details": {...}
}
```

### POST /gemini

Send a multimodal request to Gemini 2.5 Flash.

**Request Body:**
```json
{
  "messages": [
    {
      "role": "user",
      "content": [
        {"type":"text","text":"What is in this image, audio and video?"},
        {"type":"image_url","image_url":{"url":"https://live.staticflickr.com/3851/14825276609_098cac593d_b.jpg"}},
        {"type":"input_audio","input_audio":{"data":"UklGRnoGAABXQVZFZm10IBAAAAABAAEAQB","format":"wav"}},
        {"type":"video_url","video_url":{"url":"https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/1080/Big_Buck_Bunny_1080_10s_5MB.mp4"}}
      ]
    }
  ],
  "extra_headers": {
    "HTTP-Referer": "<YOUR_SITE_URL>",
    "X-OpenRouter-Title": "<YOUR_SITE_NAME>"
  },
  "extra_body": {}
}
```

**Response:**
```json
{
  "content": "...assistant response..."
}
```

## Features

- Supports reasoning mode for Grok 4.1
- Preserves reasoning details across multiple calls
- Multimodal Gemini 2.5 Flash endpoint
- FastAPI with automatic OpenAPI documentation at `/docs`

## Testing

A simple `test.py` script is included which calls both `/chat` and `/gemini` endpoints. Run:

```bash
python test.py
```

You'll need valid OpenRouter credits for the requests to succeed; you may see `402` errors otherwise.