import asyncio
from app.main import app, health_check, get_presets, run_preset, simulate_fusion, export_audit_report, analyze_multimodal

async def test_all():
    print("Testing health check...")
    h = await health_check()
    assert h["status"] == "online"
    print("[OK] Health check passed:", h["system"])

    print("Testing presets list...")
    p = await get_presets()
    assert len(p["presets"]) == 4
    print("[OK] Presets list passed:", list(p["presets"].keys()))

    print("Testing preset execution...")
    for p_id in p["presets"].keys():
        res = await run_preset(p_id)
        assert res["status"] == "success"
        conf = res["output"]["confidence"]
        dom = res["output"]["dominant_modality"]
        print(f"  [OK] Preset {p_id}: Confidence = {conf}%, Dominant = {dom}")

    print("Testing simulate endpoint...")
    sim = await simulate_fusion(
        audio_rel=85.0, image_rel=40.0, text_rel=92.0, video_rel=70.0,
        active_audio=True, active_image=True, active_text=True, active_video=True
    )
    assert "weights" in sim
    print("[OK] Simulation passed:", sim["weights"], "Confidence:", sim["confidence"])

    print("Testing report export...")
    rep = await export_audit_report({"sample": "data"})
    assert "report_id" in rep
    print("[OK] Export report passed:", rep["report_id"])

    print("Testing analyze_multimodal with text input...")
    ana = await analyze_multimodal(text="Critical sensor alert detected on runway 2")
    assert "output" in ana
    print("[OK] Text analysis passed: Confidence =", ana["output"]["confidence"])

    # Test image analysis with dummy bytes
    from PIL import Image as PILImage
    import io
    from fastapi import UploadFile
    
    img_buf = io.BytesIO()
    dummy_img = PILImage.new("RGB", (200, 200), color=(73, 109, 137))
    dummy_img.save(img_buf, format="JPEG")
    img_buf.seek(0)
    
    img_upload = UploadFile(filename="test_sample.jpg", file=img_buf)
    ana_img = await analyze_multimodal(text="Radar visual overlay", image=img_upload)
    assert "image" in ana_img["results"]
    assert "text" in ana_img["results"]
    print("[OK] Multimodal Text+Image Fusion passed: Dominant =", ana_img["output"]["dominant_modality"], "Confidence =", ana_img["output"]["confidence"])

    print("\n>>> ALL BACKEND TESTS PASSED WITH 100% SUCCESS <<<")

if __name__ == "__main__":
    asyncio.run(test_all())
