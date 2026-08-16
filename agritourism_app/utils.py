import torch
from transformers import BertTokenizer, BertForSequenceClassification
from safetensors.torch import load_file

# Define a function to load the model and tokenizer
def load_model_and_tokenizer(model_path):
     """
     Load the fine-tuned model and tokenizer into memory.
     Args:
         model_path (str):The path to the fine-tuned BERT model.
     Returns:
         tokenizer: The BERT tokenizer.
         model: The fine-tuned BERT model.
     """
     # Update to the correct PythonAnywhere path
     model_path = "/home/alicesnowdong/agritourism_toolkit/agritourism_app/models/fine_tuned_bert"

     tokenizer = BertTokenizer.from_pretrained(model_path)
     model = BertForSequenceClassification.from_pretrained(model_path)
     # Set the model to evaluation mode (important for inference)
     model.eval()
     
     # Remove GPU dependency since PythonAnywhere does not support CUDA
     model = model.to("cpu")

     return tokenizer, model 
