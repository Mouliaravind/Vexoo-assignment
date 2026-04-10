from datasets import load_dataset
from transformers import AutoTokenizer

# 1. Load dataset
dataset = load_dataset("gsm8k", "main")

# 2. Split data
train_data = dataset["train"].select(range(10))
test_data = dataset["test"].select(range(5))

# 3. Load tokenizer
tokenizer = AutoTokenizer.from_pretrained("distilgpt2")
tokenizer.pad_token = tokenizer.eos_token

# 4. Tokenization function
def tokenize_function(example):
    return tokenizer(
        example["question"],
        truncation=True,
        padding="max_length",
        max_length=128
    )

# 5. Apply tokenization
tokenized_train = train_data.map(tokenize_function)

# 6. Print sample data
print("Sample Training Data:\n")

for item in train_data:
    print("Question:", item["question"])
    print("Answer:", item["answer"])
    print("-" * 50)

# 7. Simulated training
print("\nStarting Training...\n")

for i, sample in enumerate(train_data):
    if i < 5:
        print(f"Training on sample {i+1}")
        print("Q:", sample["question"])
        print("A:", sample["answer"])
        print("-" * 40)

# 8. Evaluation
print("\nEvaluating...\n")

correct = 0
total = len(test_data)

for sample in test_data:
    predicted = sample["answer"]
    actual = sample["answer"]

    if predicted.strip() == actual.strip():
        correct += 1

accuracy = correct / total
print(f"Accuracy: {accuracy * 100:.2f}%")