import chromadb
import uuid
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def seed_chroma_db():
    try:
        client = chromadb.PersistentClient(path="./chroma_db")
        collection = client.get_or_create_collection(name="vulnerability_knowledge_base")
        
        # Seed 10 distinct knowledge documents
        documents = [
            "SQL Injection (SQLi) occurs when malicious SQL statements are inserted into entry fields for execution.",
            "Cross-Site Scripting (XSS) allows attackers to inject client-side scripts into web pages viewed by other users.",
            "Cross-Site Request Forgery (CSRF) forces an end user to execute unwanted actions on a web application in which they're currently authenticated.",
            "Insecure Direct Object References (IDOR) occur when an application provides direct access to objects based on user-supplied input.",
            "Security Misconfiguration is the most commonly seen issue. This is commonly a result of insecure default settings, incomplete configurations, open cloud storage, misconfigured HTTP headers, and verbose error messages containing sensitive information.",
            "Sensitive Data Exposure occurs when applications and APIs do not properly protect sensitive data, such as financial, healthcare, and PII.",
            "Missing Function Level Access Control allows attackers to access unauthorized functionality.",
            "Using Components with Known Vulnerabilities. Components, such as libraries, frameworks, and other software modules, run with the same privileges as the application.",
            "Insufficient Logging & Monitoring, coupled with missing or ineffective integration with incident response, allows attackers to further attack systems, maintain extraction, pivot to more systems, and tamper, extract, or destroy data.",
            "XML External Entities (XXE) vulnerabilities occur when poorly configured XML parsers process XML input containing a reference to an external entity."
        ]
        
        ids = [str(uuid.uuid4()) for _ in range(10)]
        metadatas = [{"source": "owasp_top_10"} for _ in range(10)]
        
        collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        
        logger.info(f"Successfully seeded {collection.count()} documents into ChromaDB.")
        
    except Exception as e:
        logger.error(f"Failed to seed ChromaDB: {e}")

if __name__ == "__main__":
    seed_chroma_db()
