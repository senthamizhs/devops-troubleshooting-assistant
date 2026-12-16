from devops_assistant.analyzer import analyze


def test_detects_jenkins_disk_space():
    findings = analyze("ERROR: No space left on device", "jenkins")
    assert len(findings) == 1
    assert findings[0].title == "Agent disk exhausted"
    assert findings[0].severity == "HIGH"


def test_detects_kubernetes_image_pull():
    findings = analyze("Warning Failed: ImagePullBackOff", "kubernetes")
    assert any(item.title == "Image pull failure" for item in findings)


def test_no_match_returns_empty_list():
    assert analyze("Build completed successfully", "jenkins") == []


def test_invalid_kind_raises_value_error():
    try:
        analyze("anything", "docker")
    except ValueError as exc:
        assert "kind must be" in str(exc)
    else:
        raise AssertionError("Expected ValueError")
