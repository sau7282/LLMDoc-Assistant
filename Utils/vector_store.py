# Insert text chunks with their embeddings in the Vector db


import lancedb
from lancedb.embeddings import get_registry
from lancedb.pydantic import LanceModel, Vector


embeddings = (
    get_registry().get("sentence-transformers").create(name='BAAI/bge-small-en-v1.5')
)



# Schema
# { text: vector}
class Documents(LanceModel):
  vector: Vector(embeddings.ndims()) = embeddings.VectorField()
  text: str = embeddings.SourceField()


def prepare_data(chunks, embeddings):
  """
  Helper function to prepare data to insert in LanceDB
  """

  data = []

  for chunk, embed in zip(chunks, embeddings):
    temp = {}
    temp['text'] = chunk
    temp['vector'] = embed

    data.append(temp)

  return data


def lanceDBConnection(chunks):
  """
  LanceDB insertion
  """

  db = lancedb.connect('/tmp/lancedb')

  table = db.create_table('documents', schema = Documents, mode = 'overwrite')

  data = [{'text': s} for s in chunks]

  # ingest data in table
  table.add(data)

  return table


