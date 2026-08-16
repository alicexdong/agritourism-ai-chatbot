Last login: Tue Jan 28 09:13:59 on console
/Users/alicedong/.zshrc:1: no such file or directory: /opt/homebrew/bin/brew
alicedong@Alices-MacBook-Air ~ % cd /Users/alicedong/Documents/djangoai
alicedong@Alices-MacBook-Air djangoai % source myenv/bin/activate
(myenv) alicedong@Alices-MacBook-Air djangoai % python3

>>> import pandas as pd
>>> combined_dataset = pd.read_csv('/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/csv_files/combined_dataset.csv')
>>> 
>>> from collections import Counter
>>> print(Counter(combined_dataset['label']))
Counter({2: 20360, 1: 1458, 0: 77})
>>> 
(myenv) alicedong@Alices-MacBook-Air djangoai % pip install imblearn
Collecting imblearn
  Downloading imblearn-0.0-py2.py3-none-any.whl.metadata (355 bytes)
Collecting imbalanced-learn (from imblearn)
  Downloading imbalanced_learn-0.13.0-py3-none-any.whl.metadata (8.8 kB)
Requirement already satisfied: numpy<3,>=1.24.3 in ./myenv/lib/python3.12/site-packages (from imbalanced-learn->imblearn) (2.0.2)
Requirement already satisfied: scipy<2,>=1.10.1 in ./myenv/lib/python3.12/site-packages (from imbalanced-learn->imblearn) (1.14.1)
Requirement already satisfied: scikit-learn<2,>=1.3.2 in ./myenv/lib/python3.12/site-packages (from imbalanced-learn->imblearn) (1.5.2)
Collecting sklearn-compat<1,>=0.1 (from imbalanced-learn->imblearn)
  Downloading sklearn_compat-0.1.3-py3-none-any.whl.metadata (18 kB)
Requirement already satisfied: joblib<2,>=1.1.1 in ./myenv/lib/python3.12/site-packages (from imbalanced-learn->imblearn) (1.4.2)
Requirement already satisfied: threadpoolctl<4,>=2.0.0 in ./myenv/lib/python3.12/site-packages (from imbalanced-learn->imblearn) (3.5.0)
Downloading imblearn-0.0-py2.py3-none-any.whl (1.9 kB)
Downloading imbalanced_learn-0.13.0-py3-none-any.whl (238 kB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 238.4/238.4 kB 3.1 MB/s eta 0:00:00
Downloading sklearn_compat-0.1.3-py3-none-any.whl (18 kB)
Installing collected packages: sklearn-compat, imbalanced-learn, imblearn
Successfully installed imbalanced-learn-0.13.0 imblearn-0.0 sklearn-compat-0.1.3

[notice] A new release of pip is available: 24.0 -> 25.0
[notice] To update, run: pip install --upgrade pip
(myenv) alicedong@Alices-MacBook-Air djangoai % python3
Python 3.12.4 (v3.12.4:8e8a4baf65, Jun  6 2024, 17:33:18) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import pandas as pd
>>> combined_dataset = pd.read_csv('/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/csv_files/combined_dataset.csv')
>>> from collections import Counter
>>> print(Counter(combined_dataset['label']))
Counter({2: 20360, 1: 1458, 0: 77})
>>> 
>>> # To address the imbalance, use oversampling to create a balanced dataset by increasing the number of examples for the minority classes (0 and 1).
>>> from imblearn.over_sampling import RandomOverSampler
>>> from collections import Counter
>>> 
>>> # Combine inputs and labels into a single dataset for resampling
>>> data = list(zip(inputs['input_ids'], inputs['attention_mask'], labels))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'inputs' is not defined. Did you mean: 'input'?
>>> 
>>> data = list(zip(input['input_ids'], input['attention_mask'], labels))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'builtin_function_or_method' object is not subscriptable
>>> 
>>> # debug
>>> print(type(inputs))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'inputs' is not defined. Did you mean: 'input'?
>>> 
>>> # Tokenize Your Dataset: Use the tokenizer to create the inputs dictionary containing input_ids and attention_mask.
>>> from transformers import BertTokenizer
>>> 
>>> # Initialize tokenizer
>>> tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
>>> 
>>> # Example dataset
>>> questions = ["What is agritourism?", "How to manage risks on a farm?"]
>>> labels = [0, 1]  # Example labels corresponding to the questions
>>> 
>>> # Tokenize questions
>>> inputs = tokenizer(questions, padding=True, truncation=True, return_tensors="pt")
>>> 
>>> print(inputs)
{'input_ids': tensor([[  101,  2054,  2003, 12943, 28414,  9496,  6491,  1029,   102,     0],
        [  101,  2129,  2000,  6133, 10831,  2006,  1037,  3888,  1029,   102]]), 'token_type_ids': tensor([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]), 'attention_mask': tensor([[1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]])}
>>> 
>>> # Combine Inputs and Labels: Use zip to create a dataset by combining input_ids, attention_mask, and labels:
>>> import torch
>>> # Convert labels to tensors
>>> labels = torch.tensor(labels)
>>> 
>>> # Combine data
>>> data = list(zip(inputs['input_ids'], inputs['attention_mask'], labels))
>>> 
>>> # Undersample the Majority Class.If oversampling leads to excessive data size or memory issues, you can reduce the number of examples in the majority class (2).
>>> 
>>> from imblearn.under_sampling import RandomUnderSampler
>>> 
>>> # Combine inputs and labels into a single dataset for resampling
>>> data = list(zip(inputs['input_ids'], inputs['attention_mask'], labels))
>>> 
>>> # Undersampling
>>> rus = RandomUnderSampler(random_state=42)
>>> resampled_data, resampled_labels = rus.fit_resample(data, labels)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/base.py", line 202, in fit_resample
    return super().fit_resample(X, y, **params)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/sklearn/base.py", line 1473, in wrapper
    return fit_method(estimator, *args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/base.py", line 99, in fit_resample
    X, y, binarize_y = self._check_X_y(X, y)
                       ^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/under_sampling/_prototype_selection/_random_under_sampler.py", line 102, in _check_X_y
    X = _check_X(X)
        ^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/utils/_validation.py", line 646, in _check_X
    return check_array(
           ^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/utils/_sklearn_compat.py", line 480, in check_array
    return _check_array(
           ^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/sklearn/utils/validation.py", line 1012, in check_array
    array = _asarray_with_order(array, order=order, dtype=dtype, xp=xp)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/sklearn/utils/_array_api.py", line 745, in _asarray_with_order
    array = numpy.asarray(array, order=order, dtype=dtype)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: setting an array element with a sequence. The requested array has an inhomogeneous shape after 2 dimensions. The detected shape was (2, 3) + inhomogeneous part.
>>> 
>>> # Combine input_ids and attention_mask: To ensure compatibility with RandomUnderSampler, concatenate input_ids and attention_mask into a single array for each sample.
>>> import numpy as np
>>> from imblearn.under_sampling import RandomUnderSampler
>>> # Combine input_ids and attention_mask into a single feature vector
>>> flat_data = []
>>> for i in range(len(data)):
...     input_id = data[i][0].numpy()  # Convert input_ids tensor to numpy array
...     attention_mask = data[i][1].numpy()  # Convert attention_mask tensor to numpy array
...     combined = np.concatenate([input_id, attention_mask])  # Combine input_ids and attention_mask
...     flat_data.append(combined)
... 
>>> # Convert to numpy array
>>> flat_data = np.array(flat_data)
>>> 
>>> # Ensure labels are a 1D array
>>> flat_labels = labels.numpy()
>>> 
>>> # Initialize RandomUnderSampler
>>> rus = RandomUnderSampler(random_state=42)
>>> 
>>> # Perform undersampling
>>> resampled_data, resampled_labels = rus.fit_resample(flat_data, flat_labels)
>>> 
>>> print("Resampled Data Shape:", resampled_data.shape)
Resampled Data Shape: (2, 20)
>>> print("Resampled Labels Distribution:", np.bincount(resampled_labels))
Resampled Labels Distribution: [1 1]
>>> 
>>> # Split the resampled data back into inputs and labels
>>> resampled_inputs = {
...     'input_ids': [d[0] for d in resampled_data],
...     'attention_mask': [d[1] for d in resampled_data],
... }
>>> resampled_labels = resampled_labels
>>> 
>>> print(f"Original distribution: {Counter(labels)}")
Original distribution: Counter({tensor(0): 1, tensor(1): 1})
>>> print(f"Resampled distribution: {Counter(resampled_labels)}")
Resampled distribution: Counter({np.int64(0): 1, np.int64(1): 1})
>>> 
>>> from collections import Counter
>>> print(Counter(combined_dataset['label']))
Counter({2: 20360, 1: 1458, 0: 77})
>>> 
>>> # augment the data in class 0
>>> # Synonym Replacement.Replace words in the Question or Answer fields with their synonyms using a thesaurus or a library like WordNet.
>>> from nltk.corpus import wordnet
>>> import random
>>> 
>>> # Synonym Replacement Function
>>> def synonym_replacement(text, n=1):
...     words = text.split()
...     for _ in range(n):
...         word_to_replace = random.choice(words)
...         synonyms = wordnet.synsets(word_to_replace)
...         if synonyms:
...             synonym = synonyms[0].lemmas()[0].name()
...             if synonym != word_to_replace:
...                 words = [synonym if word == word_to_replace else word for word in words]
...     return ' '.join(words)
... 
>>> # Augment Class 0
>>> class_0_data = combined_dataset[combined_dataset['label'] == 0]
>>> augmented_questions = [synonym_replacement(row['question']) for _, row in class_0_data.iterrows()]
>>> augmented_answers = [row['answer'] for _, row in class_0_data.iterrows()]
>>> 
>>> # Backtranslation.Translate text to another language and back to English using tools like Google Translate or machine translation models to paraphrase.
>>> from transformers import MarianMTModel, MarianTokenizer
>>> 
>>> # Load Translation Model
>>> tokenizer_en_to_fr = MarianTokenizer.from_pretrained('Helsinki-NLP/opus-mt-en-fr')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/utils/import_utils.py", line 1690, in __getattribute__
    requires_backends(cls, cls._backends)
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/utils/import_utils.py", line 1678, in requires_backends
    raise ImportError("".join(failed))
ImportError: 
MarianTokenizer requires the SentencePiece library but it was not found in your environment. Checkout the instructions on the
installation page of its repo: https://github.com/google/sentencepiece#installation and follow the ones
that match your environment. Please note that you may need to restart your runtime after installation.

>>> exit()
(myenv) alicedong@Alices-MacBook-Air djangoai % pip install sentencepiece
Collecting sentencepiece
  Downloading sentencepiece-0.2.0-cp312-cp312-macosx_11_0_arm64.whl.metadata (7.7 kB)
Downloading sentencepiece-0.2.0-cp312-cp312-macosx_11_0_arm64.whl (1.2 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.2/1.2 MB 5.6 MB/s eta 0:00:00
Installing collected packages: sentencepiece
Successfully installed sentencepiece-0.2.0

[notice] A new release of pip is available: 24.0 -> 25.0
[notice] To update, run: pip install --upgrade pip
(myenv) alicedong@Alices-MacBook-Air djangoai % python3
Python 3.12.4 (v3.12.4:8e8a4baf65, Jun  6 2024, 17:33:18) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> import pandas as pd
>>> combined_dataset = pd.read_csv('/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/csv_files/combined_dataset.csv')
>>> 
>>> from nltk.corpus import wordnet
>>> import random
>>> 
>>> # Synonym Replacement Function
>>> def synonym_replacement(text, n=1):
...     words = text.split()
...     for _ in range(n):
...         word_to_replace = random.choice(words)
...         synonyms = wordnet.synsets(word_to_replace)
...         if synonyms:
...             synonym = synonyms[0].lemmas()[0].name()
...             if synonym != word_to_replace:
...                 words = [synonym if word == word_to_replace else word for word in words]
...     return ' '.join(words)
... 
>>> # Augment Class 0
>>> class_0_data = combined_dataset[combined_dataset['label'] == 0]
>>> augmented_questions = [synonym_replacement(row['question']) for _, row in class_0_data.iterrows()]
>>> augmented_answers = [row['answer'] for _, row in class_0_data.iterrows()]
>>> 
>>> # Backtranslation.Translate text to another language and back to English using tools like Google Translate or machine translation models to paraphrase.
>>> from transformers import MarianMTModel, MarianTokenizer
>>> 
>>> # Load Translation Model
>>> tokenizer_en_to_fr = MarianTokenizer.from_pretrained('Helsinki-NLP/opus-mt-en-fr')
tokenizer_config.json: 100%|███████████████████████████████████████████████████████████████| 42.0/42.0 [00:00<00:00, 73.1kB/s]
source.spm: 100%|██████████████████████████████████████████████████████████████████████████| 778k/778k [00:00<00:00, 2.96MB/s]
target.spm: 100%|██████████████████████████████████████████████████████████████████████████| 802k/802k [00:00<00:00, 1.77MB/s]
vocab.json: 100%|████████████████████████████████████████████████████████████████████████| 1.34M/1.34M [00:00<00:00, 14.1MB/s]
config.json: 100%|███████████████████████████████████████████████████████████████████████| 1.42k/1.42k [00:00<00:00, 7.18MB/s]
/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/models/marian/tokenization_marian.py:175: UserWarning: Recommended: pip install sacremoses.
  warnings.warn("Recommended: pip install sacremoses.")
>>> model_en_to_fr = MarianMTModel.from_pretrained('Helsinki-NLP/opus-mt-en-fr')
pytorch_model.bin: 100%|███████████████████████████████████████████████████████████████████| 301M/301M [00:06<00:00, 46.5MB/s]
generation_config.json: 100%|████████████████████████████████████████████████████████████████| 293/293 [00:00<00:00, 4.59MB/s]
model.safetensors: 100%|███████████████████████████████████████████████████████████████████| 301M/301M [00:07<00:00, 42.5MB/s]

>>> tokenizer_fr_to_en = MarianTokenizer.from_pretrained('Helsinki-NLP/opus-mt-fr-en')
tokenizer_config.json: 100%|████████████████████████████████████████████████████████████████| 42.0/42.0 [00:00<00:00, 233kB/s]
source.spm: 100%|██████████████████████████████████████████████████████████████████████████| 802k/802k [00:00<00:00, 12.7MB/s]
target.spm: 100%|██████████████████████████████████████████████████████████████████████████| 778k/778k [00:00<00:00, 8.07MB/s]
vocab.json: 100%|████████████████████████████████████████████████████████████████████████| 1.34M/1.34M [00:00<00:00, 14.5MB/s]
config.json: 100%|███████████████████████████████████████████████████████████████████████| 1.42k/1.42k [00:00<00:00, 6.87MB/s]
>>> 
>>> model_fr_to_en = MarianMTModel.from_pretrained('Helsinki-NLP/opus-mt-fr-en')
pytorch_model.bin: 100%|███████████████████████████████████████████████████████████████████| 301M/301M [00:08<00:00, 34.9MB/s]
generation_config.json: 100%|████████████████████████████████████████████████████████████████| 293/293 [00:00<00:00, 6.27MB/s]
model.safetensors: 100%|███████████████████████████████████████████████████████████████████| 301M/301M [00:07<00:00, 38.1MB/s]

>>> def backtranslate(text):
...     # Translate to French
...     encoded_text = tokenizer_en_to_fr(text, return_tensors='pt', padding=True, truncation=True)
...     translated = model_en_to_fr.generate(**encoded_text)
...     french_text = tokenizer_en_to_fr.decode(translated[0], skip_special_tokens=True)
...     # Translate back to English
...     encoded_text = tokenizer_fr_to_en(french_text, return_tensors='pt', padding=True, truncation=True)
...     translated = model_fr_to_en.generate(**encoded_text)
...     english_text = tokenizer_fr_to_en.decode(translated[0], skip_special_tokens=True)
...     return english_text
... 
>>> # Apply Backtranslation
>>> augmented_questions = [backtranslate(row['question']) for _, row in class_0_data.iterrows()] 
>>> 
>>> augmented_answers = [backtranslate(row['answer']) for _, row in class_0_data.iterrows()]
>>> 
>>> # Noise Injection.Add random noise by inserting, deleting, or swapping words.
>>> def noise_injection(text, noise_level=0.1):
...     words = text.split()
...     num_noisy_words = max(1, int(len(words) * noise_level))
...     for _ in range(num_noisy_words):
...         operation = random.choice(['insert', 'delete', 'swap'])
...         idx = random.randint(0, len(words) - 1)
...         if operation == 'insert':
...             words.insert(idx, random.choice(words))
...         elif operation == 'delete' and len(words) > 1:
...             words.pop(idx)
...         elif operation == 'swap' and idx < len(words) - 1:
...             words[idx], words[idx + 1] = words[idx + 1], words[idx]
...     return ' '.join(words)
... 
>>> # Apply Noise Injection
>>> augmented_questions = [noise_injection(row['question']) for _, row in class_0_data.iterrows()]
>>> augmented_answers = [row['answer'] for _, row in class_0_data.iterrows()]
>>> 
>>> # Add Augmented Data Back to the Dataset
>>> import pandas as pd
>>> # Create DataFrame for Augmented Data
>>> augmented_data = pd.DataFrame({
...     'question': augmented_questions,
...     'answer': augmented_answers,
...     'label': 0  # Assign class 0
... })
>>> # Combine with Original Dataset
>>> combined_dataset = pd.concat([combined_dataset, augmented_data], ignore_index=True)
>>> print(Counter(combined_dataset['label']))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'Counter' is not defined
>>> 
>>> from collections import Counter
>>> print(Counter(combined_dataset['label']))
Counter({2: 20360, 1: 1458, 0: 154})
>>> 
>>> # Oversample the Minority Classes.To address the imbalance, use oversampling to create a balanced dataset by increasing the number of examples for the minority classes (0 and 1).
>>> from imblearn.over_sampling import RandomOverSampler
>>> from collections import Counter
>>> # Combine inputs and labels into a single dataset for resampling
>>> data = list(zip(inputs['input_ids'], inputs['attention_mask'], labels))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'inputs' is not defined. Did you mean: 'input'?
>>> 
>>> data = list(zip(inputs['input_ids'], inputs['attention_mask'], labels))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'inputs' is not defined. Did you mean: 'input'?
>>> 
>>> # Tokenize Your Dataset: Use the tokenizer to create the inputs dictionary containing input_ids and attention_mask.
>>> from transformers import BertTokenizer
>>> # Initialize tokenizer
>>> tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
>>> 
>>> # Example dataset
>>> questions = ["What is agritourism?", "How to manage risks on a farm?"]
>>> labels = [0, 1]  # Example labels corresponding to the questions
>>> # Tokenize questions
>>> inputs = tokenizer(questions, padding=True, truncation=True, return_tensors="pt")
>>> print(inputs)
{'input_ids': tensor([[  101,  2054,  2003, 12943, 28414,  9496,  6491,  1029,   102,     0],
        [  101,  2129,  2000,  6133, 10831,  2006,  1037,  3888,  1029,   102]]), 'token_type_ids': tensor([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]), 'attention_mask': tensor([[1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]])}
>>> # Combine Inputs and Labels: Use zip to create a dataset by combining input_ids, attention_mask, and labels:
>>> import torch
>>> # Convert labels to tensors
>>> labels = torch.tensor(labels)
>>> # Combine data
>>> data = list(zip(inputs['input_ids'], inputs['attention_mask'], labels))
>>> 
>>> # Resampling
>>> ros = RandomOverSampler(random_state=42)
>>> resampled_data, resampled_labels = ros.fit_resample(data, labels)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/base.py", line 202, in fit_resample
    return super().fit_resample(X, y, **params)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/sklearn/base.py", line 1473, in wrapper
    return fit_method(estimator, *args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/base.py", line 99, in fit_resample
    X, y, binarize_y = self._check_X_y(X, y)
                       ^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/over_sampling/_random_over_sampler.py", line 159, in _check_X_y
    X = _check_X(X)
        ^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/utils/_validation.py", line 646, in _check_X
    return check_array(
           ^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/imblearn/utils/_sklearn_compat.py", line 480, in check_array
    return _check_array(
           ^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/sklearn/utils/validation.py", line 1012, in check_array
    array = _asarray_with_order(array, order=order, dtype=dtype, xp=xp)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/sklearn/utils/_array_api.py", line 745, in _asarray_with_order
    array = numpy.asarray(array, order=order, dtype=dtype)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: setting an array element with a sequence. The requested array has an inhomogeneous shape after 2 dimensions. The detected shape was (2, 3) + inhomogeneous part.
>>> 
>>> # Combine input_ids and attention_mask: To ensure compatibility with RandomUnderSampler, concatenate input_ids and attention_mask into a single array for each sample.
>>> import numpy as np
>>> from imblearn.under_sampling import RandomUnderSampler
>>> # Combine input_ids and attention_mask into a single feature vector
>>> flat_data = []
>>> for i in range(len(data)):
...     input_id = data[i][0].numpy()  # Convert input_ids tensor to numpy array
...     attention_mask = data[i][1].numpy()  # Convert attention_mask tensor to numpy array
...     combined = np.concatenate([input_id, attention_mask])  # Combine input_ids and attention_mask
...     flat_data.append(combined)
... 
>>> # Convert to numpy array
>>> flat_data = np.array(flat_data)
>>> 
>>> # Ensure labels are a 1D array
>>> flat_labels = labels.numpy()
>>> 
>>> # Initialize RandomUnderSampler
>>> rus = RandomUnderSampler(random_state=42)
>>> 
>>> # Perform undersampling
>>> resampled_data, resampled_labels = rus.fit_resample(flat_data, flat_labels)
>>> 
>>> print("Resampled Data Shape:", resampled_data.shape)
Resampled Data Shape: (2, 20)
>>> print("Resampled Labels Distribution:", np.bincount(resampled_labels))
Resampled Labels Distribution: [1 1]
>>> 
>>> # Split the resampled data back into inputs and labels
>>> resampled_inputs = {
...     'input_ids': [d[0] for d in resampled_data],
...     'attention_mask': [d[1] for d in resampled_data],
... }
>>> resampled_labels = resampled_labels
>>> 
>>> print(f"Original distribution: {Counter(labels)}")
Original distribution: Counter({tensor(0): 1, tensor(1): 1})
>>> print(f"Resampled distribution: {Counter(resampled_labels)}")
Resampled distribution: Counter({np.int64(0): 1, np.int64(1): 1})
>>> 
>>> #Weighted Loss Function.Instead of modifying the dataset, assign higher weights to the minority classes during training. This encourages the model to pay more attention to them.
>>> 
>>> from torch.nn import CrossEntropyLoss
>>> # Compute class weights
>>> class_counts = Counter(labels)
>>> total_samples = sum(class_counts.values())
>>> class_weights = {cls: total_samples / count for cls, count in class_counts.items()}
>>> 
>>> # Convert weights to a tensor
>>> weights = torch.tensor([class_weights[0], class_weights[1], class_weights[2]], dtype=torch.float).to(device)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 0
>>> # Use the weighted loss
>>> loss_function = CrossEntropyLoss(weight=weights)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'weights' is not defined
>>> 
>>> # Ensure class_weights is Computed Correctly
>>> from sklearn.utils.class_weight import compute_class_weight
>>> import numpy as np
>>> 
>>> # Unique labels and their counts
>>> labels = combined_dataset['label'].values  # Ensure 'label' column exists
>>> unique_labels = np.unique(labels)
>>> 
>>> # Compute class weights
>>> class_weights = compute_class_weight(class_weight='balanced', classes=unique_labels, y=labels)
>>> 
>>> # Convert to tensor
>>> weights = torch.tensor(class_weights, dtype=torch.float).to(device)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'device' is not defined
>>> 
>>> print("Class Weights:", class_weights)
Class Weights: [47.55844156  5.02331962  0.35972495]
>>> print("Unique Labels:", unique_labels)
Unique Labels: [0 1 2]
>>> 
>>> print(Counter(combined_dataset['label']))
Counter({2: 20360, 1: 1458, 0: 154})
>>> 
>>> # integrate the computed weights into your loss function and training loop
>>> # Step 1: Define Weighted Loss Function
>>> import torch.nn as nn
>>> # Convert class weights to a tensor and define the loss function
>>> weights_tensor = torch.tensor(class_weights, dtype=torch.float).to(device)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'device' is not defined
>>> 
>>> import torch
>>> 
>>> # Check if GPU is available, otherwise use CPU
>>> device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
>>> 
>>> print(f"Using device: {device}")
Using device: cpu
>>> 
>>> # Move the model to the selected device
>>> model = model.to(device)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'model' is not defined
>>> 
>>> # Define and Initialize model
>>> from transformers import BertForSequenceClassification
>>> 
>>> # Define the number of labels in your classification task
>>> num_labels = 3  # Adjust this based on your dataset
>>> 
>>> # Initialize the model
>>> model = BertForSequenceClassification.from_pretrained(
...     "bert-base-uncased",
...     num_labels=num_labels  # Number of classes
... )
Some weights of BertForSequenceClassification were not initialized from the model checkpoint at bert-base-uncased and are newly initialized: ['classifier.bias', 'classifier.weight']
You should probably TRAIN this model on a down-stream task to be able to use it for predictions and inference.
>>> 
>>> #move model to devise
>>> device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
>>> model = model.to(device)
>>> 
>>> # Training loop
>>> # Fine-Tune: Use a standard training loop to adjust the model's weights, including the randomly initialized classification head
>>> optimizer = torch.optim.AdamW(model.parameters(), lr=5e-5)
>>> 
>>> for epoch in range(num_epochs):
...     model.train()
...     for batch in train_loader:  # Ensure `train_loader` is defined
...         inputs = batch['input_ids'].to(device)
...         attention_mask = batch['attention_mask'].to(device)
...         labels = batch['labels'].to(device)
...         optimizer.zero_grad()
...         outputs = model(input_ids=inputs, attention_mask=attention_mask, labels=labels)
...         loss = outputs.loss
...         loss.backward()
...         optimizer.step()
... 
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'num_epochs' is not defined
>>> 
>>> # Define the number of epochs
>>> num_epochs = 3
>>> 
>>> # Define the training loop
>>> for epoch in range(num_epochs):
...     model.train()
...     total_loss = 0
...     for batch in train_loader:  # Assuming train_loader is your DataLoader
...         # Move data to the device (CPU/GPU)
...         inputs = batch['input_ids'].to(device)
...         attention_mask = batch['attention_mask'].to(device)
...         labels = batch['labels'].to(device)
...         # Reset gradients
...         optimizer.zero_grad()
...         # Forward pass
...         outputs = model(input_ids=inputs, attention_mask=attention_mask, labels=labels)
...         # Compute loss
...         loss = outputs.loss
...         total_loss += loss.item()
...         # Backward pass and optimization
...         loss.backward()
...         optimizer.step()
...     print(f"Epoch {epoch + 1}/{num_epochs}, Loss: {total_loss / len(train_loader)}")
... 
BertForSequenceClassification(
  (bert): BertModel(
    (embeddings): BertEmbeddings(
      (word_embeddings): Embedding(30522, 768, padding_idx=0)
      (position_embeddings): Embedding(512, 768)
      (token_type_embeddings): Embedding(2, 768)
      (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
      (dropout): Dropout(p=0.1, inplace=False)
    )
    (encoder): BertEncoder(
      (layer): ModuleList(
        (0-11): 12 x BertLayer(
          (attention): BertAttention(
            (self): BertSdpaSelfAttention(
              (query): Linear(in_features=768, out_features=768, bias=True)
              (key): Linear(in_features=768, out_features=768, bias=True)
              (value): Linear(in_features=768, out_features=768, bias=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
            (output): BertSelfOutput(
              (dense): Linear(in_features=768, out_features=768, bias=True)
              (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
          )
          (intermediate): BertIntermediate(
            (dense): Linear(in_features=768, out_features=3072, bias=True)
            (intermediate_act_fn): GELUActivation()
          )
          (output): BertOutput(
            (dense): Linear(in_features=3072, out_features=768, bias=True)
            (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
            (dropout): Dropout(p=0.1, inplace=False)
          )
        )
      )
    )
    (pooler): BertPooler(
      (dense): Linear(in_features=768, out_features=768, bias=True)
      (activation): Tanh()
    )
  )
  (dropout): Dropout(p=0.1, inplace=False)
  (classifier): Linear(in_features=768, out_features=3, bias=True)
)
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
NameError: name 'train_loader' is not defined
>>> 
>>> # Steps to Define train_loader.
>>> # Prepare the Dataset: Ensure you have a dataset that includes input_ids, attention_mask, and labels.
>>> 
>>> from torch.utils.data import Dataset
>>> class CustomDataset(Dataset):
...     def __init__(self, input_ids, attention_mask, labels):
...         self.input_ids = input_ids
...         self.attention_mask = attention_mask
...         self.labels = labels
...     def __len__(self):
...         return len(self.input_ids)
...     def __getitem__(self, idx):
...         return {
...             'input_ids': self.input_ids[idx],
...             'attention_mask': self.attention_mask[idx],
...             'labels': self.labels[idx]
...         }
... 
>>> dataset = CustomDataset(input_ids, attention_masks, labels)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'input_ids' is not defined. Did you mean: 'input_id'?
>>> 
>>> from transformers import BertTokenizer
>>> 
>>> tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
>>> 
>>> # Example dataset
>>> questions = combined_dataset["question"].tolist()
>>> labels = combined_dataset["label"].tolist()
>>> 
>>> # Tokenize
>>> encoding = tokenizer(
...     questions,
...     padding=True,
...     truncation=True,
...     max_length=128,
...     return_tensors="pt"
... )
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils_base.py", line 2868, in __call__
    encodings = self._call_one(text=text, text_pair=text_pair, **all_kwargs)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils_base.py", line 2956, in _call_one
    return self.batch_encode_plus(
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils_base.py", line 3158, in batch_encode_plus
    return self._batch_encode_plus(
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils.py", line 888, in _batch_encode_plus
    first_ids = get_input_ids(ids)
                ^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils.py", line 868, in get_input_ids
    raise ValueError(
ValueError: Input is not valid. Should be a string, a list/tuple of strings or a list/tuple of integers.
>>> 
>>> # Verify the Input Format: Ensure the Question column in your dataset contains text (strings). If the column contains any non-string values (e.g., numbers, NaN, or other data types), the tokenizer will raise this error.
>>> # Check the data type of the Question column
>>> print(combined_dataset["question"].dtype)  # Should be `object` (string)
object
>>> # Check for non-string values
>>> print(combined_dataset["question"].apply(lambda x: isinstance(x, str)).value_counts())
question
True     21954
False       18
Name: count, dtype: int64
>>> 
>>> # Test with the first few rows
>>> sample_questions = combined_dataset["question"].head(5).tolist()
>>> encoding = tokenizer(
...     sample_questions,
...     padding=True,
...     truncation=True,
...     max_length=128,
...     return_tensors="pt"
... )
>>> print(encoding)
{'input_ids': tensor([[  101,  2129,  2000,  9958,  2062,  5731,  2000,  2026,  3888,  1029,
           102,     0,     0],
        [  101,  2054, 14245,  2024,  2734,  2005, 12943, 28414,  9496,  6491,
          3450,  1029,   102],
        [  101,  2054,  2003, 12943, 28414,  9496,  6491,  1029,   102,     0,
             0,     0,     0],
        [  101,  2054,  2024,  1996,  3423,  5918,  2005, 12943, 28414,  9496,
          6491,  1029,   102],
        [  101,  2054,  2024,  1996,  3808,  5918,  2005, 12943, 28414,  9496,
          6491,  1029,   102]]), 'token_type_ids': tensor([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]), 'attention_mask': tensor([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]])}
>>> 
>>> for i, question in enumerate(combined_dataset["question"]):
...     try:
...         tokenizer(question, return_tensors="pt")
...     except ValueError:
...         print(f"Invalid input at index {i}: {question}")

>>> # Preprocess the Dataset: After ensuring all entries in the Question column are valid, preprocess the dataset for tokenization
>>> questions = combined_dataset["question"].tolist()
>>> labels = combined_dataset["label"].tolist()
>>> 
>>> # Tokenize
>>> encoding = tokenizer(
...     questions,
...     padding=True,
...     truncation=True,
...     max_length=128,
...     return_tensors="pt"
... )
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils_base.py", line 2868, in __call__
    encodings = self._call_one(text=text, text_pair=text_pair, **all_kwargs)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils_base.py", line 2956, in _call_one
    return self.batch_encode_plus(
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils_base.py", line 3158, in batch_encode_plus
    return self._batch_encode_plus(
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils.py", line 888, in _batch_encode_plus
    first_ids = get_input_ids(ids)
                ^^^^^^^^^^^^^^^^^^
  File "/Users/alicedong/Documents/djangoai/myenv/lib/python3.12/site-packages/transformers/tokenization_utils.py", line 868, in get_input_ids
    raise ValueError(
ValueError: Input is not valid. Should be a string, a list/tuple of strings or a list/tuple of integers.
>>> 
>>> # Locate and Inspect Non-String Values: You identified that 18 rows are not strings. Filter and inspect them:
>>> invalid_rows = combined_dataset[~combined_dataset["question"].apply(lambda x: isinstance(x, str))]
>>> print(invalid_rows)
    
>>> combined_dataset["question"] = combined_dataset["question"].fillna("Unknown")
>>> combined_dataset["question"] = combined_dataset["question"].astype(str)
>>> combined_dataset = combined_dataset[combined_dataset["question"].apply(lambda x: isinstance(x, str))]
>>> 
>>> print(invalid_rows)   
>>> 
>>> combined_dataset = combined_dataset[combined_dataset["question"].apply(lambda x: isinstance(x, str))]
>>> 
>>> print(invalid_rows)
>>> 
>>> print(combined_dataset["question"].apply(lambda x: isinstance(x, str)).value_counts())
question
True    21972
Name: count, dtype: int64
>>> 
>>> #Tokenize Again: Retry the tokenization step
>>> questions = combined_dataset["question"].tolist()
>>> encoding = tokenizer(
...     questions,
...     padding=True,
...     truncation=True,
...     max_length=128,
...     return_tensors="pt"
... )
>>> print(encoding)  # Ensure no errors
{'input_ids': tensor([[  101,  2129,  2000,  ...,     0,     0,     0],
        [  101,  2054, 14245,  ...,     0,     0,     0],
        [  101,  2054,  2003,  ...,     0,     0,     0],
        ...,
        [  101,  2043,  1996,  ...,     0,     0,     0],
        [  101,  2043,  1996,  ...,     0,     0,     0],
        [  101,  2043,  1996,  ...,     0,     0,     0]]), 'token_type_ids': tensor([[0, 0, 0,  ..., 0, 0, 0],
        [0, 0, 0,  ..., 0, 0, 0],
        [0, 0, 0,  ..., 0, 0, 0],
        ...,
        [0, 0, 0,  ..., 0, 0, 0],
        [0, 0, 0,  ..., 0, 0, 0],
        [0, 0, 0,  ..., 0, 0, 0]]), 'attention_mask': tensor([[1, 1, 1,  ..., 0, 0, 0],
        [1, 1, 1,  ..., 0, 0, 0],
        [1, 1, 1,  ..., 0, 0, 0],
        ...,
        [1, 1, 1,  ..., 0, 0, 0],
        [1, 1, 1,  ..., 0, 0, 0],
        [1, 1, 1,  ..., 0, 0, 0]])}
>>> 
>>> print(combined_dataset.info())
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 21972 entries, 0 to 21971
Data columns (total 3 columns):
 #   Column    Non-Null Count  Dtype 
---  ------    --------------  ----- 
 0   question  21972 non-null  object
 1   answer    21736 non-null  object
 2   label     21972 non-null  int64 
dtypes: int64(1), object(2)
memory usage: 515.1+ KB
None
>>> print(combined_dataset.head())
                                            question                                             answer  label
0           How to attract more visitors to my farm?  Focus on experiential marketing, such as farm-...      0
1  What permits are needed for agritourism activi...  Check local zoning regulations and fire safety...      0
2                               What is agritourism?  Agritourism is a commercial activity that comb...      0
3   What are the legal requirements for agritourism?  Agritourism may change a farm's legal obligati...      0
4  What are the safety requirements for agritourism?  Agritourism events may need to comply with hea...      0
>>> 
>>> # Preprocess the Dataset: After ensuring all entries in the Question column are valid, preprocess the dataset for tokenization
>>> questions = combined_dataset["question"].tolist()
>>> labels = combined_dataset["label"].tolist()
>>> 
>>> # Tokenize
>>> encoding = tokenizer(
...     questions,
...     padding=True,
...     truncation=True,
...     max_length=128,
...     return_tensors="pt"
... )
>>> input_ids = encoding["input_ids"]
>>> attention_masks = encoding["attention_mask"]
>>> labels = torch.tensor(labels)
>>> 
>>> print(input_ids.shape)  # Should be (num_samples, max_length)
torch.Size([21972, 63])
>>> print(attention_masks.shape)  # Should match input_ids
torch.Size([21972, 63])
>>> print(labels.shape)  # Should be (num_samples,)
torch.Size([21972])
>>> 
>>> # Steps to Define train_loader. Prepare the Dataset: Ensure you have a dataset that includes input_ids, attention_mask, and labels.
>>> from torch.utils.data import Dataset
>>> class CustomDataset(Dataset):
...     def __init__(self, input_ids, attention_mask, labels):
...         self.input_ids = input_ids
...         self.attention_mask = attention_mask
...         self.labels = labels
...     def __len__(self):
...         return len(self.input_ids)
...     def __getitem__(self, idx):
...         return {
...             'input_ids': self.input_ids[idx],
...             'attention_mask': self.attention_mask[idx],
...             'labels': self.labels[idx]
...         }
... 
>>> # Use this dataset class to initialize your data:
>>> dataset = CustomDataset(input_ids, attention_masks, labels)
>>> 
>>> # Split the Data: Split the dataset into training and validation sets using train_test_split
>>> from sklearn.model_selection import train_test_split
>>> 
>>> train_inputs, val_inputs, train_masks, val_masks, train_labels, val_labels = train_test_split(
...     input_ids, attention_masks, labels, test_size=0.1, random_state=42
... )
>>> # Create DataLoaders: Use DataLoader to create the train_loader and val_loader
>>> from torch.utils.data import DataLoader, TensorDataset
>>> 
>>> train_data = TensorDataset(train_inputs, train_masks, train_labels)
>>> val_data = TensorDataset(val_inputs, val_masks, val_labels)
>>> 
>>> train_loader = DataLoader(train_data, batch_size=16, shuffle=True)
>>> val_loader = DataLoader(val_data, batch_size=16, shuffle=False)
>>> 
>>> # Updated Training Code
>>> # Import necessary libraries
>>> import torch
>>> from transformers import BertForSequenceClassification
>>> 
>>> # Define the number of epochs
>>> num_epochs = 3
>>> 
>>> # Define the training loop
>>> for epoch in range(num_epochs):
...     model.train()
...     total_loss = 0
...     for batch in train_loader:  # Assuming train_loader is your DataLoader
...          # Move data to the device (CPU/GPU)
...         inputs = batch['input_ids'].to(device)
...         attention_mask = batch['attention_mask'].to(device)
...         labels = batch['labels'].to(device)
...         # Reset gradients
...         optimizer.zero_grad()
...         # Forward pass
...         outputs = model(input_ids=inputs, attention_mask=attention_mask, labels=labels)
...         # Compute loss
...         loss = outputs.loss
...         total_loss += loss.item()
...         # Backward pass and optimization
...         loss.backward()
...         optimizer.step()
...     print(f"Epoch {epoch + 1}/{num_epochs}, Loss: {total_loss / len(train_loader)}")
... 
BertForSequenceClassification(
  (bert): BertModel(
    (embeddings): BertEmbeddings(
      (word_embeddings): Embedding(30522, 768, padding_idx=0)
      (position_embeddings): Embedding(512, 768)
      (token_type_embeddings): Embedding(2, 768)
      (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
      (dropout): Dropout(p=0.1, inplace=False)
    )
    (encoder): BertEncoder(
      (layer): ModuleList(
        (0-11): 12 x BertLayer(
          (attention): BertAttention(
            (self): BertSdpaSelfAttention(
              (query): Linear(in_features=768, out_features=768, bias=True)
              (key): Linear(in_features=768, out_features=768, bias=True)
              (value): Linear(in_features=768, out_features=768, bias=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
            (output): BertSelfOutput(
              (dense): Linear(in_features=768, out_features=768, bias=True)
              (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
          )
          (intermediate): BertIntermediate(
            (dense): Linear(in_features=768, out_features=3072, bias=True)
            (intermediate_act_fn): GELUActivation()
          )
          (output): BertOutput(
            (dense): Linear(in_features=3072, out_features=768, bias=True)
            (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
            (dropout): Dropout(p=0.1, inplace=False)
          )
        )
      )
    )
    (pooler): BertPooler(
      (dense): Linear(in_features=768, out_features=768, bias=True)
      (activation): Tanh()
    )
  )
  (dropout): Dropout(p=0.1, inplace=False)
  (classifier): Linear(in_features=768, out_features=3, bias=True)
)
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
TypeError: list indices must be integers or slices, not str
>>> 
>>> # Inspect the Batch Structure: Print the structure of batch to verify its type and content
>>> for batch in train_loader:
...     print(batch)
...     break
... 
[tensor([[ 101, 2054, 5320,  ...,    0,    0,    0],
        [ 101, 2054, 2003,  ...,    0,    0,    0],
        [ 101, 2054, 2000,  ...,    0,    0,    0],
        ...,
        [ 101, 2043, 9260,  ...,    0,    0,    0],
        [ 101, 2129, 2172,  ...,    0,    0,    0],
        [ 101, 2043, 2000,  ...,    0,    0,    0]]), tensor([[1, 1, 1,  ..., 0, 0, 0],
        [1, 1, 1,  ..., 0, 0, 0],
        [1, 1, 1,  ..., 0, 0, 0],
        ...,
        [1, 1, 1,  ..., 0, 0, 0],
        [1, 1, 1,  ..., 0, 0, 0],
        [1, 1, 1,  ..., 0, 0, 0]]), tensor([2, 2, 2, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 2, 2, 2])]
>>> 
>>> # Since batch is a list-like structure, you need to access its elements using integer indices. Here's the corrected training loop tailored to your batch structure. 
>>> # Input IDs (tokenized input sequences): batch[0]; Attention Mask (indicates non-padded tokens): batch[1]; Labels (corresponding target classes): batch[2]
>>> # Corrected Training Loop
>>> for epoch in range(num_epochs):
...     model.train()
...     total_loss = 0
...     for batch in train_loader:
...         # Move data to the appropriate device
...         input_ids = batch[0].to(device)  # Input IDs
...         attention_mask = batch[1].to(device)  # Attention Mask
...         labels = batch[2].to(device)  # Labels
...         # Reset gradients
...         optimizer.zero_grad()
...         # Forward pass
...         outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
...         # Compute loss
...         loss = outputs.loss
...         total_loss += loss.item()
...         # Backward pass and optimization
...         loss.backward()
...         optimizer.step()
...     # Print average loss for the epoch
...     print(f"Epoch {epoch + 1}/{num_epochs}, Loss: {total_loss / len(train_loader)}")
... 
BertForSequenceClassification(
  (bert): BertModel(
    (embeddings): BertEmbeddings(
      (word_embeddings): Embedding(30522, 768, padding_idx=0)
      (position_embeddings): Embedding(512, 768)
      (token_type_embeddings): Embedding(2, 768)
      (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
      (dropout): Dropout(p=0.1, inplace=False)
    )
    (encoder): BertEncoder(
      (layer): ModuleList(
        (0-11): 12 x BertLayer(
          (attention): BertAttention(
            (self): BertSdpaSelfAttention(
              (query): Linear(in_features=768, out_features=768, bias=True)
              (key): Linear(in_features=768, out_features=768, bias=True)
              (value): Linear(in_features=768, out_features=768, bias=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
            (output): BertSelfOutput(
              (dense): Linear(in_features=768, out_features=768, bias=True)
              (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
          )
          (intermediate): BertIntermediate(
            (dense): Linear(in_features=768, out_features=3072, bias=True)
            (intermediate_act_fn): GELUActivation()
          )
          (output): BertOutput(
            (dense): Linear(in_features=3072, out_features=768, bias=True)
            (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
            (dropout): Dropout(p=0.1, inplace=False)
          )
        )
      )
    )
    (pooler): BertPooler(
      (dense): Linear(in_features=768, out_features=768, bias=True)
      (activation): Tanh()
    )
  )
  (dropout): Dropout(p=0.1, inplace=False)
  (classifier): Linear(in_features=768, out_features=3, bias=True)
)



Epoch 1/3, Loss: 0.05841718871060447
BertForSequenceClassification(
  (bert): BertModel(
    (embeddings): BertEmbeddings(
      (word_embeddings): Embedding(30522, 768, padding_idx=0)
      (position_embeddings): Embedding(512, 768)
      (token_type_embeddings): Embedding(2, 768)
      (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
      (dropout): Dropout(p=0.1, inplace=False)
    )
    (encoder): BertEncoder(
      (layer): ModuleList(
        (0-11): 12 x BertLayer(
          (attention): BertAttention(
            (self): BertSdpaSelfAttention(
              (query): Linear(in_features=768, out_features=768, bias=True)
              (key): Linear(in_features=768, out_features=768, bias=True)
              (value): Linear(in_features=768, out_features=768, bias=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
            (output): BertSelfOutput(
              (dense): Linear(in_features=768, out_features=768, bias=True)
              (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
          )
          (intermediate): BertIntermediate(
            (dense): Linear(in_features=768, out_features=3072, bias=True)
            (intermediate_act_fn): GELUActivation()
          )
          (output): BertOutput(
            (dense): Linear(in_features=3072, out_features=768, bias=True)
            (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
            (dropout): Dropout(p=0.1, inplace=False)
          )
        )
      )
    )
    (pooler): BertPooler(
      (dense): Linear(in_features=768, out_features=768, bias=True)
      (activation): Tanh()
    )
  )
  (dropout): Dropout(p=0.1, inplace=False)
  (classifier): Linear(in_features=768, out_features=3, bias=True)
)


Epoch 2/3, Loss: 0.026424018074629314
BertForSequenceClassification(
  (bert): BertModel(
    (embeddings): BertEmbeddings(
      (word_embeddings): Embedding(30522, 768, padding_idx=0)
      (position_embeddings): Embedding(512, 768)
      (token_type_embeddings): Embedding(2, 768)
      (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
      (dropout): Dropout(p=0.1, inplace=False)
    )
    (encoder): BertEncoder(
      (layer): ModuleList(
        (0-11): 12 x BertLayer(
          (attention): BertAttention(
            (self): BertSdpaSelfAttention(
              (query): Linear(in_features=768, out_features=768, bias=True)
              (key): Linear(in_features=768, out_features=768, bias=True)
              (value): Linear(in_features=768, out_features=768, bias=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
            (output): BertSelfOutput(
              (dense): Linear(in_features=768, out_features=768, bias=True)
              (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
              (dropout): Dropout(p=0.1, inplace=False)
            )
          )
          (intermediate): BertIntermediate(
            (dense): Linear(in_features=768, out_features=3072, bias=True)
            (intermediate_act_fn): GELUActivation()
          )
          (output): BertOutput(
            (dense): Linear(in_features=3072, out_features=768, bias=True)
            (LayerNorm): LayerNorm((768,), eps=1e-12, elementwise_affine=True)
            (dropout): Dropout(p=0.1, inplace=False)
          )
        )
      )
    )
    (pooler): BertPooler(
      (dense): Linear(in_features=768, out_features=768, bias=True)
      (activation): Tanh()
    )
  )
  (dropout): Dropout(p=0.1, inplace=False)
  (classifier): Linear(in_features=768, out_features=3, bias=True)
)


Epoch 3/3, Loss: 0.014402468805919529
>>> 
>>> model_save_path = "/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/fine_tuned_bert"
>>> model.save_pretrained(model_save_path)
>>> tokenizer.save_pretrained(model_save_path)
('/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/fine_tuned_bert/tokenizer_config.json', '/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/fine_tuned_bert/special_tokens_map.json', '/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/fine_tuned_bert/vocab.txt', '/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/fine_tuned_bert/added_tokens.json')
>>> 
