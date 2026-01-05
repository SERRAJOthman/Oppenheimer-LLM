import torch
from model import GPTLanguageModel, n_embd, n_head, n_layer, block_size
from tokenizer import CharacterTokenizer

def check_load():
    try:
        tokenizer = CharacterTokenizer('my_gpt_tokenizer.json')
        vocab_size = tokenizer.vocab_size
        print(f"Vocab size: {vocab_size}")
        
        model = GPTLanguageModel(vocab_size)
        
        print(f"Attempting to load finetuned_gpt_ultrafeedback.pth...")
        state_dict = torch.load('finetuned_gpt_ultrafeedback.pth', map_location='cpu')
        
        # Check for key mismatches
        model_keys = set(model.state_dict().keys())
        sd_keys = set(state_dict.keys())
        
        missing = model_keys - sd_keys
        unexpected = sd_keys - model_keys
        
        if missing:
            print(f"Missing keys: {list(missing)[:10]}...")
        if unexpected:
            print(f"Unexpected keys: {list(unexpected)[:10]}...")
            # Try to infer n_embd from some key
            for k in state_dict:
                if 'token_embedding_table.weight' in k:
                    print(f"Token embedding shape: {state_dict[k].shape}")
                if 'blocks.0.ln1.weight' in k:
                    print(f"LayerNorm weight shape: {state_dict[k].shape}")
        
        model.load_state_dict(state_dict)
        print("Model loaded successfully!")
        
        # Test generation
        context = torch.zeros((1, 1), dtype=torch.long)
        generated = model.generate(context, max_new_tokens=20)[0].tolist()
        print(f"Generated indices: {generated}")
        print(f"Decoded: {tokenizer.decode(generated)}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_load()
