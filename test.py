import requests

resp = requests.post(
    "http://localhost:8000/chat",
    json={
        "messages": [
            {"role": "user", "content": "Hello, Grok!"}
        ],
        "reasoning": False
    }
)
print(resp.status_code, resp.json())

# --- gemini test ---
resp2 = requests.post(
    "http://localhost:8000/gemini",
    json={
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "What is in this image, audio and video?"},
                    {"type": "image_url", "image_url": {"url": "https://live.staticflickr.com/3851/14825276609_098cac593d_b.jpg"}},
                    {"type": "input_audio", "input_audio": {"data": "UklGRnoGAABXQVZFZm10IBAAAAABAAEAQB", "format": "wav"}},
                    {"type": "video_url", "video_url": {"url": "https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/1080/Big_Buck_Bunny_1080_10s_5MB.mp4"}}
                ]
            }
        ],
        "extra_headers": {
            "HTTP-Referer": "http://example.com",
            "X-OpenRouter-Title": "ExampleSite"
        },
        "extra_body": {}
    }
)
print("Gemini response", resp2.status_code, resp2.json())