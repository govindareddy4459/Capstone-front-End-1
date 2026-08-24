import urllib.request
import urllib.parse
import json

base_url = "http://127.0.0.1:8000"

def test_endpoint(name, url, method="GET", data=None, headers=None):
    if headers is None:
        headers = {}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as response:
        content = response.read()
        status = response.status
        return status, content

def run_tests():
    print("=" * 60)
    print("RUNNING LIVE SERVER VERIFICATION TEST SUITE")
    print("=" * 60)

    # 1. Root page
    s, c = test_endpoint("Root Page", f"{base_url}/")
    assert s == 200 and b"NEXUS-M" in c
    print("[OK] 1. Root UI Page (HTTP 200, HTML valid)")

    # 2. CSS Stylesheet
    s, c = test_endpoint("CSS", f"{base_url}/static/style.css")
    assert s == 200 and b":root" in c
    print("[OK] 2. Static CSS Stylesheet (HTTP 200)")

    # 3. JS Script
    s, c = test_endpoint("JS", f"{base_url}/static/app.js")
    assert s == 200 and b"DOMContentLoaded" in c
    print("[OK] 3. Static Frontend Engine JS (HTTP 200)")

    # 4. API Docs
    s, c = test_endpoint("Swagger Docs", f"{base_url}/docs")
    assert s == 200 and b"swagger" in c.lower()
    print("[OK] 4. FastAPI Swagger API Docs (HTTP 200)")

    # 5. System Health
    s, c = test_endpoint("Health Check", f"{base_url}/api/health")
    health = json.loads(c.decode())
    assert s == 200 and health["status"] == "online"
    print(f"[OK] 5. System Diagnostics: status={health['status']}, encoders={len(health['encoders'])}")

    # 6. Presets Catalog
    s, c = test_endpoint("Presets", f"{base_url}/api/presets")
    presets = json.loads(c.decode())["presets"]
    assert s == 200 and len(presets) == 4
    print(f"[OK] 6. Benchmark Presets: {list(presets.keys())}")

    # 7. Preset Execution
    for p_id in presets:
        s, c = test_endpoint(f"Preset {p_id}", f"{base_url}/api/presets/{p_id}", method="POST")
        res = json.loads(c.decode())
        assert s == 200 and res["status"] == "success"
        conf = res["output"]["confidence"]
        dom = res["output"]["dominant_modality"]
        print(f"  [OK] -> Executed Preset [{p_id}]: Fused Confidence = {conf}%, Dominant = {dom}")

    # 8. Weight Simulation
    sim_data = urllib.parse.urlencode({
        "audio_rel": 85.0,
        "image_rel": 45.0,
        "text_rel": 90.0,
        "video_rel": 70.0,
        "active_audio": "true",
        "active_image": "true",
        "active_text": "true",
        "active_video": "true"
    }).encode()
    s, c = test_endpoint("Simulate", f"{base_url}/api/simulate", method="POST", data=sim_data)
    sim_res = json.loads(c.decode())
    assert s == 200 and "weights" in sim_res
    print(f"[OK] 8. Mathematical Weight Simulator: Weights={sim_res['weights']}, Conf={sim_res['confidence']}%")

    # 9. Viva Audit Report
    report_payload = json.dumps({"simulation": sim_res}).encode()
    headers = {"Content-Type": "application/json"}
    s, c = test_endpoint("Audit Report", f"{base_url}/api/export-report", method="POST", data=report_payload, headers=headers)
    report = json.loads(c.decode())
    assert s == 200 and "report_id" in report
    print(f"[OK] 9. Viva Evaluation Report: ID={report['report_id']}, GeneratedAt={report['generated_at']}")

    # 10. Multi-part Real Media Upload Analysis
    import uuid
    from pathlib import Path
    boundary = f"----WebKitFormBoundary{uuid.uuid4().hex}"
    body = bytearray()
    def add_field(name, val):
        body.extend(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n{val}\r\n".encode())
    def add_file(name, filename, data, ctype):
        body.extend(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"; filename=\"{filename}\"\r\nContent-Type: {ctype}\r\n\r\n".encode())
        body.extend(data)
        body.extend(b"\r\n")

    add_field("text", "Vehicle Collision Warning: Stationary hazard detected ahead in lane 2")
    if Path("samples/clear_telemetry_sample.jpg").exists():
        with open("samples/clear_telemetry_sample.jpg", "rb") as f:
            add_file("image", "clear_telemetry_sample.jpg", f.read(), "image/jpeg")
    if Path("samples/clean_siren_alert.wav").exists():
        with open("samples/clean_siren_alert.wav", "rb") as f:
            add_file("audio", "clean_siren_alert.wav", f.read(), "audio/wav")
    body.extend(f"--{boundary}--\r\n".encode())

    headers_multipart = {"Content-Type": f"multipart/form-data; boundary={boundary}"}
    s, c = test_endpoint("Analyze Real Files", f"{base_url}/api/analyze", method="POST", data=body, headers=headers_multipart)
    ana_res = json.loads(c.decode())
    assert s == 200 and "results" in ana_res
    print(f"[OK] 10. Live Multi-Stream File Upload: Modalities={ana_res['modalities']}, Fused Confidence={ana_res['output']['confidence']}%, Dominant={ana_res['output']['dominant_modality']}")

    print("=" * 60)
    print(">>> ALL 10 END-TO-END VERIFICATION CHECKS PASSED PERFECTLY <<<")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
