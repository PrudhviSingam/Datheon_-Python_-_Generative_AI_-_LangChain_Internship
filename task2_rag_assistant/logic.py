from pathlib import Path
import io
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from common import ask
DEFAULT=Path(__file__).parent/'knowledge'/'sample_knowledge.txt'
def load(upload):
 if upload is None:return [(DEFAULT.name,DEFAULT.read_text(encoding='utf-8'))]
 raw=upload.getvalue()
 if upload.name.lower().endswith('.txt'):return [(upload.name,raw.decode('utf-8',errors='replace'))]
 return [(f'{upload.name}, page {i}',p.extract_text() or '') for i,p in enumerate(PdfReader(io.BytesIO(raw)).pages,1)]
def answer(question,upload=None):
 if not question.strip():raise ValueError('Enter a question.')
 docs=[]
 for source,text in load(upload):
  for start in range(0,len(text),750):
   chunk=text[start:start+750].strip()
   if chunk:docs.append((source,chunk))
 if not docs:raise ValueError('No readable text found.')
 mat=TfidfVectorizer(stop_words='english').fit_transform([x[1] for x in docs]+[question]);scores=cosine_similarity(mat[-1],mat[:-1]).ravel();idx=scores.argsort()[::-1][:min(4,len(docs))];chosen=[docs[i] for i in idx if scores[i]>0] or [docs[i] for i in idx[:2]]
 context='\n\n'.join(f'[Source: {s}]\n{t}' for s,t in chosen)
 out=ask(f'Answer only from this context. If unsupported, say it was not found. Do not invent facts.\nCONTEXT:\n{context}\nQUESTION: {question}')
 return out,[f'{s}: {t[:300]}' for s,t in chosen]
