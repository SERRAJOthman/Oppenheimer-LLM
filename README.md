# Oppenheimer LLM ⚛️

A sophisticated AI chat application powered by a custom implementation of the GPT architecture. This project features a fine-tuned, character-level transformer model capable of engaging in intelligent conversations, served via a high-performance FastAPI backend and presented through a sleek, glassmorphism-inspired interface.

![Oppenheimer LLM Banner](static/banner_placeholder.png) 
*(Note: Add a screenshot of your UI here as `static/banner_placeholder.png` or link to an image)*

## 🚀 Features

- **Custom GPT Architecture**: A full PyTorch implementation of a decoder-only Transformer featuring Causal Self-Attention and multi-head mechanisms.
- **Character-Level Tokenization**: efficient, custom-built tokenizer designed for granular text processing.
- **FastAPI Native**: Built on FastAPI for high-performance, asynchronous inference serving.
- **Modern UI/UX**: A responsive, dark-themed frontend with glassmorphism effects, connect status indicators, and real-time streaming-like experience.
- **GPU Acceleration**: Built to leverage CUDA if available, seamlessly falling back to CPU.

## 🛠️ Tech Stack

- **Core AI**: Python, PyTorch
- **Backend Service**: FastAPI, Uvicorn, Pydantic
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Model**: GPT (Generative Pre-trained Transformer) variant

## 📦 Installation

1.  **Clone the repository**
    ```bash
    git clone https://github.com/yourusername/oppenheimer-llm.git
    cd oppenheimer-llm
    ```

2.  **Install Dependencies**
    Ensure you have Python installed. It is recommended to use a virtual environment.
    ```bash
    # Create virtual environment
    python -m venv .venv
    
    # Activate execution (Windows)
    .venv\Scripts\activate
    
    # Install PyTorch (Specific command may vary based on your system)
    pip install torch --index-url https://download.pytorch.org/whl/cu118
    
    # Install other requirements
    pip install -r requirements.txt
    ```

3.  **Model Checks**
    Ensure your model weights file `finetuned_gpt_ultrafeedback.pth` is placed in the root directory.

## 🚦 Usage

Start the application server:

```bash
python app.py
```

The server will start on `http://0.0.0.0:8000`.
Open your web browser and navigate to:
`http://localhost:8000`

## 🧠 Model Architecture

The model is a custom GPT configuration:
- **Context Window**: 768 tokens
- **Layers**: 12 Transformer blocks
- **Heads**: 12 Attention heads
- **Embedding Dim**: 768
- **Vocab Size**: Dynamic (based on tokenizer/checkpoint)

## 📁 Project Structure

```
├── app.py                  # FastAPI application entry point
├── model.py                # PyTorch GPT model definition
├── tokenizer.py            # Custom character tokenizer
├── finetuned_gpt...pth     # Pre-trained model weights
├── static/                 # Frontend assets (HTML, CSS, JS)
└── requirements.txt        # Project dependencies
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
