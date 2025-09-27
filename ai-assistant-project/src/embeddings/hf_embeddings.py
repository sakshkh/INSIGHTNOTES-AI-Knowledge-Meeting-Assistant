class HFEmbeddings:
    def __init__(self):
        self.model = self.load_embedding_model()

    def load_embedding_model(self):
        from transformers import AutoModel, AutoTokenizer
        model_name = "sentence-transformers/all-MiniLM-L6-v2"
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModel.from_pretrained(model_name)
        return tokenizer, model

    def generate_embeddings(self, text):
        tokenizer, model = self.model
        inputs = tokenizer(text, return_tensors='pt', padding=True, truncation=True)
        with torch.no_grad():
            embeddings = model(**inputs).last_hidden_state.mean(dim=1)
        return embeddings.numpy()