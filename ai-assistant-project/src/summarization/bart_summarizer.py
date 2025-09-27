class BartSummarizer:
    def __init__(self):
        from transformers import BartForConditionalGeneration, BartTokenizer
        
        self.model_name = "facebook/bart-large-cnn"
        self.tokenizer = BartTokenizer.from_pretrained(self.model_name)
        self.model = BartForConditionalGeneration.from_pretrained(self.model_name)

    def summarize_text(self, text, max_length=130, min_length=30, do_sample=False):
        inputs = self.tokenizer.encode(text, return_tensors="pt", max_length=1024, truncation=True)
        summary_ids = self.model.generate(inputs, max_length=max_length, min_length=min_length, do_sample=do_sample)
        summary = self.tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        return summary

    def load_model(self):
        return self.model, self.tokenizer