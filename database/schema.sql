PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS documents (
 id TEXT PRIMARY KEY, filename TEXT NOT NULL, file_hash TEXT NOT NULL UNIQUE,
 file_type TEXT NOT NULL CHECK(file_type IN ('pdf','txt')),
 upload_timestamp TEXT NOT NULL, page_count INTEGER, file_size INTEGER NOT NULL CHECK(file_size >= 0),
 processing_status TEXT NOT NULL CHECK(processing_status IN ('pending','processing','processed','failed')),
 error_message TEXT
);
CREATE TABLE IF NOT EXISTS chunks (
 id TEXT PRIMARY KEY, document_id TEXT NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
 chunk_index INTEGER NOT NULL, page_number INTEGER, content TEXT NOT NULL,
 vector_id TEXT NOT NULL UNIQUE, UNIQUE(document_id, chunk_index)
);
CREATE INDEX IF NOT EXISTS idx_chunks_document ON chunks(document_id);
CREATE INDEX IF NOT EXISTS idx_documents_status ON documents(processing_status);
CREATE TABLE IF NOT EXISTS conversations (
 id TEXT PRIMARY KEY, title TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS messages (
 id TEXT PRIMARY KEY, conversation_id TEXT NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
 role TEXT NOT NULL CHECK(role IN ('user','assistant','system')),
 content TEXT NOT NULL, created_at TEXT NOT NULL, source_metadata TEXT NOT NULL DEFAULT '[]'
);
CREATE INDEX IF NOT EXISTS idx_messages_conversation_time ON messages(conversation_id, created_at);
CREATE TABLE IF NOT EXISTS evaluation_runs (
 id TEXT PRIMARY KEY, dataset_name TEXT NOT NULL, model_name TEXT,
 configuration TEXT NOT NULL, metrics TEXT NOT NULL, created_at TEXT NOT NULL
);
