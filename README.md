# Famous Face Detector

A web application that detects and identifies celebrity faces in images using computer vision and large language models. The application provides detailed information about the detected celebrity, including their profession, nationality, and notable achievements.

## Features

- Face detection using OpenCV
- Celebrity recognition using Groq LLM API
- Real-time face highlighting with adjustable detection box
- Detailed celebrity information retrieval
- Simple and intuitive web interface

## Demo

Here are some examples of the application in action:

![Demo 1](img/Demo1.png)
_Celebrity detection and information display_

![Demo 2](img/Demo2.png)
_Interactive Q&A about the detected celebrity_

![Demo 3](img/Demo3.png)
_Face detection with adjustable highlighting_

![Demo 4](img/Demo4.png)
_Detailed biographical information_

## Prerequisites

- Python 3.12+
- OpenCV
- Flask
- NumPy
- Groq API access

## Installation

1. Clone the repository:

```bash
git clone https://github.com/1morshed1/famous-face-detector.git
cd famous-face-detector
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set up environment variables:
   Create a `.env` file in the root directory and add your Groq API key:

```bash
GROQ_API_KEY=your_api_key_here
```

## Project Structure

```
famous-face-detector/
├── app/
│   ├── utils/
│   │   ├── face_detector.py    # Face detection and celebrity recognition
│   │   ├── image_handler.py    # Image processing utilities
│   │   └── qa_engine.py        # Q&A functionality about celebrities
│   ├── routes.py              # Flask routes
│   └── __init__.py            # Flask app initialization
├── static/
│   └── style.css             # CSS styles
├── templates/
│   └── index.html            # Web interface
├── app.py                    # Main application file
└── requirements.txt          # Project dependencies
```

## Usage

### Running Locally

1. Start the application:

```bash
python app.py
```

2. Open a web browser and navigate to `http://localhost:5000`

### Running with Docker

1. Build the Docker image:

```bash
docker build -t famous-face-detector .
```

2. Run the container:

```bash
docker run -p 5000:5000 --env-file .env famous-face-detector
```

3. Open a web browser and navigate to `http://localhost:5000`

### Deploying to Kubernetes

The application includes Kubernetes deployment configuration in `kubernetes-deplyment.yaml`. To deploy:

1. Ensure you have kubectl configured with your cluster

2. Deploy the application:

```bash
kubectl apply -f kubernetes-deplyment.yaml
```

3. Get the service URL:

```bash
kubectl get svc llmops-app
```

3. Upload an image containing a celebrity's face

4. The application will:
   - Detect and highlight the face
   - Identify the celebrity
   - Display biographical information
   - Allow you to ask questions about the detected celebrity

## Features in Detail

### Face Detection

- Uses OpenCV's Haar Cascade Classifier
- Automatically detects and highlights faces in uploaded images
- Configurable detection box size and position

### Celebrity Recognition

- Utilizes Groq's LLM API for celebrity identification
- Provides structured information including:
  - Full Name
  - Profession
  - Nationality
  - Famous For
  - Top Achievements

### Q&A System

- Interactive question-answering about the detected celebrity
- Powered by Groq's LLM
- Provides concise and accurate responses

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- OpenCV for face detection
- Groq for LLM API services
- Flask for web framework
