# NexEra 3D Learning Platform

A Flask-based web application for generating 3D models from text, images, or audio inputs using AI APIs, designed for workplace training modules.

## Features

- **Input Options**: Text descriptions, image uploads (JPG/PNG), or audio files (MP3/WAV)
- **AI-Powered Generation**: Uses Meshy.ai for 3D model creation from text/images
- **Model Processing**: Auto-scales, centers, and applies materials to GLB models
- **3D Viewer**: Interactive Three.js viewer with orbit controls, wireframe toggle, and color randomization
- **Educational Summaries**: Claude AI-generated summaries for training context
- **Fallback Mode**: Generates basic primitives (sphere/box/cylinder) for development without API keys

## Setup

1. **Clone and Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Create .env File**:
   Create a `.env` file in the project root with your API keys:
   ```
   ANTHROPIC_API_KEY=your_anthropic_key_here
   MESHY_API_KEY=your_meshy_key_here      # Get free tier at meshy.ai
   OPENAI_API_KEY=your_openai_key_here     # For Whisper (audio) + GPT-4V (image analysis)
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```
   Visit `http://localhost:5000`

## Usage

1. **Text Input**: Type a description like "a yellow construction hard hat"
2. **Image Upload**: Upload a JPG/PNG image of an object
3. **Audio Upload**: Upload an MP3/WAV file describing the object
4. Click "Generate 3D Model" - processing may take 30-60 seconds
5. View the generated model in the 3D viewer
6. Use controls to rotate, zoom, toggle wireframe, or randomize colors
7. Download the GLB file for use in other applications
8. Read the AI-generated educational summary

## Project Structure

- `app.py`: Main Flask application with routes
- `pipeline/`: Processing modules
  - `input_handler.py`: Handles text, image (GPT-4V), and audio (Whisper) inputs
  - `model_generator.py`: Generates 3D models via Meshy API with fallback primitives
  - `model_processor.py`: Processes models (scale, center, material) using trimesh
  - `summary_generator.py`: Creates educational summaries with Claude
- `static/`: CSS and JS (currently unused, viewer is inline in HTML)
- `templates/index.html`: Main UI with Three.js viewer
- `uploads/`: Temporary storage for raw models
- `models/`: Processed GLB outputs
- `requirements.txt`: Python dependencies

## API Keys

- **Meshy.ai**: Free tier available, provides text-to-3D and image-to-3D generation
- **Anthropic Claude**: For generating educational summaries
- **OpenAI**: For Whisper (audio transcription) and GPT-4V (image description)

## Development Notes

- The application includes a fallback mode that generates simple 3D primitives when Meshy API key is not set
- Models are processed to fit within a ±1 unit bounding box and centered at origin
- The 3D viewer uses Three.js with OrbitControls for interaction
- All processing happens server-side; client-side is pure HTML/CSS/JS

## Troubleshooting

- **API Errors**: Ensure all API keys are set correctly in `.env`
- **Model Generation Timeout**: Meshy API can take up to 3 minutes; increase timeout if needed
- **Import Errors**: Install all dependencies from `requirements.txt`
- **Viewer Issues**: Ensure modern browser with WebGL support
- **File Uploads**: Check permissions on `uploads/` and `models/` directories