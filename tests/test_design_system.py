from app.design import apply_design_system


def test_shared_design_system_is_injected_before_head_close():
    document = "<!doctype html><html><head><title>AutoFlow</title></head><body></body></html>"

    result = apply_design_system(document)

    assert result.index('id="autoflow-design-system"') < result.index("</head>")
    assert ":root" in result
    assert "prefers-reduced-motion" in result


def test_shared_design_system_is_not_injected_twice():
    document = "<html><head></head><body></body></html>"

    once = apply_design_system(document)
    twice = apply_design_system(once)

    assert twice.count('id="autoflow-design-system"') == 1


def test_non_html_document_is_returned_unchanged():
    document = '{"status":"ok"}'

    assert apply_design_system(document) == document
