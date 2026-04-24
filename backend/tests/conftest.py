import sys
from unittest.mock import MagicMock
import numpy as np

# Mock sentence_transformers before any app module imports to prevent
# downloading/loading the actual ML model during tests.
mock_st = MagicMock()
mock_model_instance = MagicMock()
mock_model_instance.encode.return_value = np.array([0.5, 0.3, 0.2])
mock_st.SentenceTransformer.return_value = mock_model_instance
sys.modules['sentence_transformers'] = mock_st
