import pytest
from unittest.mock import patch
import numpy as np

# conftest.py mocks sentence_transformers before this import runs
from app.services.matcher import compute_similarity


def test_compute_similarity_identical_texts():
    """Test that identical texts produce a similarity score between 0 and 1."""
    with patch("app.services.matcher.embedder") as mock_embedder:
        vec = np.array([1.0, 0.0, 0.0])
        mock_embedder.encode.return_value = vec
        score = compute_similarity("software engineer", "software engineer")
        assert 0.0 <= score <= 1.0


def test_compute_similarity_returns_float():
    """Test that compute_similarity returns a float."""
    with patch("app.services.matcher.embedder") as mock_embedder:
        mock_embedder.encode.side_effect = [
            np.array([1.0, 0.0, 0.0]),
            np.array([0.0, 1.0, 0.0]),
        ]
        score = compute_similarity("python developer", "java developer")
        assert isinstance(score, float)


def test_compute_similarity_range():
    """Test that similarity score is between 0 and 1."""
    with patch("app.services.matcher.embedder") as mock_embedder:
        mock_embedder.encode.side_effect = [
            np.array([1.0, 0.5, 0.3]),
            np.array([0.2, 0.8, 0.1]),
        ]
        score = compute_similarity("resume text", "job description")
        assert 0.0 <= score <= 1.0
