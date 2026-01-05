import torch
import sys

print("Python version:", sys.version)
print("PyTorch version:", torch.__version__)

try:
    print("\n=== Attempting to load model ===")
    data = torch.load('finetuned_gpt_ultrafeedback.pth', map_location='cpu', weights_only=False)
    
    print(f"\nType of loaded data: {type(data)}")
    
    if isinstance(data, dict):
        print(f"Dictionary keys: {list(data.keys())[:10]}")
        if 'token_embedding_table.weight' in data:
            print(f"Token embedding shape: {data['token_embedding_table.weight'].shape}")
    else:
        print(f"Loaded object type: {type(data)}")
        print(f"Has state_dict: {hasattr(data, 'state_dict')}")
        if hasattr(data, 'state_dict'):
            sd = data.state_dict()
            print(f"State dict keys: {list(sd.keys())[:10]}")
        
    print("\n=== Success! ===")
    
except Exception as e:
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()
