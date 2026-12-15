//! MemoryBackend trait for all storage backends.

use openjarvis_core::{StrawberryError, RetrievalResult};
use serde_json::Value;

pub trait MemoryBackend: Send + Sync {
    fn backend_id(&self) -> &str;
    fn store(
        &self,
        content: &str,
        source: &str,
        metadata: Option<&Value>,
    ) -> Result<String, StrawberryError>;
    fn retrieve(
        &self,
        query: &str,
        top_k: usize,
    ) -> Result<Vec<RetrievalResult>, StrawberryError>;
    fn delete(&self, doc_id: &str) -> Result<bool, StrawberryError>;
    fn clear(&self) -> Result<(), StrawberryError>;
    fn count(&self) -> Result<usize, StrawberryError>;
}
