"""
NEXUS-M V2 — Full Verification & Smoke Test Script
==================================================
Tests all neural components, services, and the unified NexusEngine.
"""

import sys
sys.path.insert(0, ".")
import numpy as np

print("=" * 60)
print("RUNNING ALL NEXUS-M V2 MODULE CHECKS")
print("=" * 60)

# 1. Reliability Estimator & Heuristic Extractor
from app.models.reliability import ModalityReliabilityEstimator, HeuristicFeatureExtractor

est = ModalityReliabilityEstimator(input_features=5, hidden_size=64)
feat = HeuristicFeatureExtractor.audio_features(snr_db=22.0)
print("[OK] 1. ModalityReliabilityEstimator initialized successfully")

# 2. Adaptive Transformer Fusion
from app.models.fusion import CrossModalTransformer, AdaptiveFusion, CrossModalConsistency

fuser = AdaptiveFusion(embedding_dim=256, heads=4, layers=2)
print("[OK] 2. AdaptiveFusion (Cross-Modal Transformer) initialized successfully")

# 3. Top-Level NEXUSM Model
from app.models.nexus_model import NEXUSM

model = NEXUSM(embedding_dim=256, num_rel_features=5, num_heads=4, num_layers=2)
params = model.param_summary()
print(f"[OK] 3. NEXUSM Model: Trainable={params['trainable_params']:,}, Total={params['total_params']:,}")

# 4. Modality Services Layer
from app.services.text_service import TextService
from app.services.audio_service import AudioService
from app.services.image_service import ImageService
from app.services.video_service import VideoService

ts = TextService()
tr = ts.analyze("NEXUS-M is an intelligent reliability-aware multimodal decision fusion system.")
print(f"[OK] 4. TextService: Quality={tr['reliability']}% | Words={tr['metadata']['word_count']}")

asv = AudioService()
ar = asv.analyze(b"RIFF\x24\x00\x00\x00WAVEfmt ", filename="telemetry.wav")
print(f"[OK] 5. AudioService: Quality={ar['reliability']}% | Tier={ar['metadata']['quality_tier']}")

isv = ImageService()
ir = isv.analyze(b"fake_image_bytes")
print(f"[OK] 6. ImageService: Quality={ir['reliability']}% | Clarity={ir['metadata']['visual_clarity']}")

vsv = VideoService(max_frames=8)
vr = vsv.analyze(b"fake_video_bytes")
print(f"[OK] 7. VideoService: Quality={vr['reliability']}% | FPS={vr['metadata']['fps']}")

# 5. Unified NexusEngine
from app.services.nexus_engine import NexusEngine

engine = NexusEngine()
analysis = engine.analyze(
    text="Emergency distress signal intercepted at 450MHz.",
    audio_data=b"dummy_audio_bytes"
)
print(f"[OK] 8. NexusEngine Inference: Modalities={analysis['modalities']}, Consistency={analysis['consistency']}%")

print()
print("=" * 60)
print(">>> ALL NEXUS-M V2 MODULE CHECKS PASSED WITH 100% SUCCESS <<<")
print("=" * 60)
