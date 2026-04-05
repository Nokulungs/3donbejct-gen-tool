import openai, base64
from PIL import Image
import io

def handle_input(request):
    """Returns (object_description: str, input_type: str)"""

    # --- TEXT ---
    if request.form.get('text'):
        return request.form['text'].strip(), 'text'

    # --- IMAGE ---
    if 'image' in request.files:
        file = request.files['image']
        img_bytes = file.read()
        b64 = base64.b64encode(img_bytes).decode()
        
        # Use GPT-4V to describe the object in the image
        client = openai.OpenAI()
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{
                "role": "user",
                "content": [
                    {"type": "image_url",
                     "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
                    {"type": "text",
                     "text": "Describe the main object in this image in 1-2 sentences, suitable for generating a 3D model. Focus on shape, colour, and key features. No background."}
                ]
            }],
            max_tokens=100
        )
        description = response.choices[0].message.content.strip()
        return description, 'image'

    # --- AUDIO ---
    if 'audio' in request.files:
        file = request.files['audio']
        audio_bytes = file.read()
        
        # Transcribe with Whisper
        client = openai.OpenAI()
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=("audio.mp3", audio_bytes, "audio/mpeg")
        )
        return transcript.text.strip(), 'audio'

    raise ValueError("No valid input provided (text, image, or audio required)")