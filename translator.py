from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Hindi translation model
MODEL_NAME = "Helsinki-NLP/opus-mt-en-hi"

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# Load translation model
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)


def translator(text):
    # Convert English text into tokens
    inputs = tokenizer(
        text,
        return_tensors="pt",
        padding=True,
        truncation=True,
        max_length=128
    )

    # Generate Hindi translation
    output = model.generate(
        **inputs,
        max_length=128,
        num_beams=5,
        early_stopping=True
    )

    # Convert model output back into normal text
    final_text = tokenizer.decode(
        output[0],
        skip_special_tokens=False
    )

    return final_text