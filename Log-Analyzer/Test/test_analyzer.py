from analyzer import analyze_logs

def test_analyze_logs():
    results = analyze_logs("sample_logs.json")
    assert len(results) == 2
    assert results[0]["suspicious"] is True
    assert results[1]["suspicious"] is True
