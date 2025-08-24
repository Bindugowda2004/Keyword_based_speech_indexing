import datasets, torch, torchaudio
from transformers import Wav2Vec2ForSequenceClassification, Wav2Vec2FeatureExtractor, TrainingArguments, Trainer

dname = "superb"
config = "ks"
raw = datasets.load_dataset(dname, config)

labels = raw["train"].features["label"].names
extractor = Wav2Vec2FeatureExtractor.from_pretrained("facebook/wav2vec2-base")
model = Wav2Vec2ForSequenceClassification.from_pretrained("facebook/wav2vec2-base", num_labels=len(labels))

samplerate = 16000

def preprocess(batch):
    audio = batch["audio"]
    if audio["sampling_rate"] != samplerate:
        x = torchaudio.functional.resample(torch.tensor(audio["array"]), audio["sampling_rate"], samplerate).numpy()
    else:
        x = audio["array"]
    inputs = extractor(x, sampling_rate=samplerate, return_tensors="pt", padding=True)
    batch["input_values"] = inputs.input_values[0]
    batch["labels"] = batch["label"]
    return batch

proc = raw.cast_column("audio", datasets.Audio(sampling_rate=samplerate)).map(preprocess)

args = TrainingArguments(
    output_dir="kws-out", per_device_train_batch_size=8, per_device_eval_batch_size=8,
    evaluation_strategy="steps", save_steps=1000, logging_steps=100, num_train_epochs=3,
)

trainer = Trainer(model=model, args=args, train_dataset=proc["train"], eval_dataset=proc["validation"])
trainer.train()
model.save_pretrained("kws-model")
extractor.save_pretrained("kws-model")
