from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import torch
from model import GPTLanguageModel, device, block_size
from tokenizer import CharacterTokenizer
import os

app = FastAPI()

# Global variables for model and tokenizer
model = None
tokenizer = None

class ChatRequest(BaseModel):
    message: str
    max_tokens: int = 100

class ChatResponse(BaseModel):
    response: str

@app.on_event("startup")
async def load_model():
    global model, tokenizer
    print("Loading tokenizer...")
    tokenizer = CharacterTokenizer('my_gpt_tokenizer.json')
    
    print("Loading model...")
    
    if os.path.exists('finetuned_gpt_ultrafeedback.pth'):
        try:
            # Load checkpoint
            checkpoint = torch.load('finetuned_gpt_ultrafeedback.pth', map_location=device, weights_only=False)
            
            # Extract config
            if 'config' in checkpoint:
                config = checkpoint['config']
                print(f"Loaded config from checkpoint: vocab_size={config.vocab_size}, n_layer={config.n_layer}")
            else:
                # Create default config with correct vocab size
                from model import GPTConfig
                config = GPTConfig()
                config.vocab_size = 3215  # Based on your checkpoint
                print(f"Using default config with vocab_size={config.vocab_size}")
            
            # Create model with correct config
            from model import GPT
            model = GPT(config)
            
            # Load weights
            if 'model_state_dict' in checkpoint:
                model.load_state_dict(checkpoint['model_state_dict'], strict=False)
                print("Model loaded successfully from checkpoint!")
            else:
                model.load_state_dict(checkpoint, strict=False)
                print("Model loaded successfully!")
                
        except Exception as e:
            print(f"Warning: Could not load model weights: {e}")
            print("Using untrained model for demonstration")
            from model import GPTConfig, GPT
            config = GPTConfig()
            config.vocab_size = tokenizer.vocab_size
            model = GPT(config)
    else:
        print("Warning: Model file not found, using untrained model")
        from model import GPTConfig, GPT
        config = GPTConfig()
        config.vocab_size = tokenizer.vocab_size
        model = GPT(config)
    
    model.to(device)
    model.eval()




@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, message="Model not loaded yet")
    
    try:
        # Encode the input
        context = tokenizer.encode(request.message)
        if not context:
            context = [0]  # Start with newline if empty
        
        # Convert to tensor
        context_tensor = torch.tensor([context], dtype=torch.long, device=device)
        
        # Generate response
        with torch.no_grad():
            generated = model.generate(context_tensor, max_new_tokens=request.max_tokens)
        
        # Decode the response
        response_text = tokenizer.decode(generated[0].tolist())
        
        return ChatResponse(response=response_text)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
async def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "tokenizer_loaded": tokenizer is not None
    }

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_root():
    return FileResponse("static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
