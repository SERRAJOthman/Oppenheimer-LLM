import json
import os

class CharacterTokenizer:
    def __init__(self, tokenizer_path):
        if not os.path.exists(tokenizer_path):
            raise FileNotFoundError(f"Tokenizer file not found at {tokenizer_path}")
        
        with open(tokenizer_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        self.stoi = data['stoi']
        self.itos = {int(k): v for k, v in data['itos'].items()}
        self.vocab_size = len(self.stoi)

    def encode(self, s):
        return [self.stoi[c] for c in s if c in self.stoi]

    def decode(self, l):
        return ''.join([self.itos[i] for i in l])

# Example usage
if __name__ == "__main__":
    tokenizer = CharacterTokenizer('my_gpt_tokenizer.json')
    text = "Hello!"
    encoded = tokenizer.encode(text)
    decoded = tokenizer.decode(encoded)
    print(f"Original: {text}")
    print(f"Encoded: {encoded}")
    print(f"Decoded: {decoded}")
