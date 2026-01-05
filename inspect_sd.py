import torch

def inspect_sd():
    print("Loading state dict...")
    sd = torch.load('finetuned_gpt_ultrafeedback.pth', map_location='cpu')
    print(f"Number of keys: {len(sd.keys())}")
    for k in sorted(sd.keys()):
        print(f"{k}: {sd[k].shape}")

if __name__ == "__main__":
    inspect_sd()
