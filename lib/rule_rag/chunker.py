# lib/rule-rag/chunker.py

from typing import List
from pathlib import Path

class DocChunker:
    """Class handling file reading and text chunking logic."""

    @staticmethod
    def split_into_chunks(doc_file_path: str) -> List[str]:
        """
        Reads the document and splits content into chunks separated by double newlines.
        It resolves the path relative to the chunker.py file location.
        """
        # Get the directory where chunker.py resides
        current_dir = Path(__file__).parent 
        # Construct the absolute path to the document
        full_path = current_dir / doc_file_path 

        try:
            # Read the file content
            content = full_path.read_text(encoding='utf-8')
        except FileNotFoundError:
            print(f"Error: Document file not found at {full_path}")
            return []
        except Exception as e:
             print(f"Error reading file {full_path}: {e}")
             return []

        # Split by empty line and remove blank chunks
        return [chunk.strip() for chunk in content.split("\n\n") if chunk.strip()]