from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_174d0b():
    raw = [" bravo ", "delta\n", "  ", "quartz"]
    assert process_data(raw) == ["bravo", "delta", "quartz"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
