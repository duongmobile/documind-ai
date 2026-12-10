from core.retrieval import Retriever
from core.types import Chunk
from core.vector_store import VectorHit


def test_filter_scores_and_sqlite_metadata_boundary():
    trusted = Chunk("c", "allowed", "trusted.pdf", 0, 3, "trusted evidence", "good")
    unrelated = Chunk("other", "blocked", "other.pdf", 0, 1, "other evidence", "other")

    class Catalog:
        def processed_ids(self):
            return ["allowed", "blocked"]

        def indexed_chunks(self, vector_ids):
            assert vector_ids == ["orphan", "good", "other", "good"]
            return {"good": trusted, "other": unrelated}

    class Embed:
        def embed_query(self, question):
            assert question == "Câu hỏi"
            return [1., 0.]

    class Vectors:
        def query(self, vector, top_k, document_ids):
            assert (vector, top_k, document_ids) == ([1., 0.], 4, ["allowed"])
            return [VectorHit("orphan", .1), VectorHit("good", .25), VectorHit("other", .5), VectorHit("good", .6)]

    retrieval = Retriever(Catalog(), Embed(), Vectors())
    result = retrieval.retrieve(" Câu hỏi ", 4, ["allowed"])
    assert len(result) == 1 and result[0].chunk == trusted and result[0].score == .75
    assert retrieval.retrieve("Câu hỏi", 4, []) == []
