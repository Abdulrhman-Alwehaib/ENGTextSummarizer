import os
from transformers import AutoTokenizer
from datasets import load_dataset,load_from_disk
from textSummarizer.entity.entity import DataTransformationConfiguration
class DataTransformation:
    def __init__(self, config: DataTransformationConfiguration):
        self.config = config
        self.tokenizer = AutoTokenizer.from_pretrained(config.TokenizerName)

    def _tokenize_dialogue(self, dialogues):
        processed = [d if d is not None else "" for d in dialogues]
        return self.tokenizer(
        processed,
        max_length=1024,
        truncation=True,
        padding=False
    )

    def _tokenize_summary(self, summaries):
        processed = [s if s is not None else "" for s in summaries]
        with self.tokenizer.as_target_tokenizer():
            return self.tokenizer(
            processed,
            max_length=128,
            truncation=True,
            padding=False
        )

    def convert_examples_to_features(self, example_batch):
        input_encodings = self._tokenize_dialogue(example_batch['dialogue'])
        
        target_encodings = self._tokenize_summary(example_batch['summary'])
        return {
            'input_ids': input_encodings['input_ids'],
            'attention_mask': input_encodings['attention_mask'],
            'labels': target_encodings['input_ids']
        }

    def run(self):
        raw_dataset = load_from_disk(self.config.inputData)
        processed_dataset = raw_dataset.map(
            self.convert_examples_to_features,
            batched=True
        )
        output_dir = os.path.join(self.config.root_dir, "samsum_dataset")
        processed_dataset.save_to_disk(output_dir)