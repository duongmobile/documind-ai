from core.chunker import chunk_pages
from core.types import PageText

def test_chunk_metadata_and_page_boundaries():
 chunks=chunk_pages([PageText(1,"A"*90),PageText(2,"B"*90)],"d","file.pdf",chunk_size=40,overlap=5)
 assert len(chunks)>2 and {c.page_number for c in chunks}=={1,2}
 assert all(c.document_id=="d" and c.content for c in chunks)
 assert len({c.id for c in chunks})==len(chunks)
