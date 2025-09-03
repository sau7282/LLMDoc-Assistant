# Recursive Text splitter

import nltk

nltk.download('punkt')


from nltk.tokenize import sent_tokenize

import re


def recursive_text_splitter(text, max_chunk_length = 1000, overlap = 100):

  """
  Helper function for chunking text recursively

  """

  # Initialize the result

  result = []
  current_chunk_count = 0
  separator = ["\n", " "]


  _splits = re.split(f"({separator})", text)

  splits = [_splits[i] + _splits[i+1] for i in range(1, len(_splits), 2)]
  for i in range(len(splits)):
    if current_chunk_count !=0:
      chunk = "". join(
          splits[
              current_chunk_count - overlap : current_chunk_count + max_chunk_length
          ]
      )
    else:
      chunk = "".join(splits[0: max_chunk_length])

    if len(chunk) > 0:
      result.append("".join(chunk))
    current_chunk_count += max_chunk_length


  return result




