from scanner import scan_file, scan_folder


def test_scan_file_detects_credentials(tmp_path, capsys):
    # Create a temporary file with a fake credential
    test_file = tmp_path / "test_credentials.py"
    test_file.write_text('api_key = "sk_live_123456"\npassword = "secret123"\n')
    
    scan_file(str(test_file))
    
    captured = capsys.readouterr()
    assert "[ALERT] Suspicious line: api_key" in captured.out
    assert "[ALERT] Suspicious line: password" in captured.out

def test_scan_file_ignores_clean_code(tmp_path, capsys):
    # Create a temporary file with no credentials
    test_file = tmp_path / "test_clean.py"
    test_file.write_text('x = 10\nname = "Fabiano"\nprint("hello")\n')
    
    scan_file(str(test_file))
    
    captured = capsys.readouterr()
    assert "[ALERT]" not in captured.out

def test_scan_file_not_found(capsys):
    scan_file("non_existent_file.py")
    captured = capsys.readouterr()
    assert "File not found" in captured.out

def test_scan_folder_finds_credentials(tmp_path, capsys):
    # Create a temporary folder with a file that has a credential
    test_folder = tmp_path / "src"
    test_folder.mkdir()
    test_file = test_folder / "app.py"
    test_file.write_text('SECRET_TOKEN = "ghp_1234567890"\n')
    
    scan_folder(str(test_folder))
    
    captured = capsys.readouterr()
    assert "[ALERT] Suspicious line: SECRET_TOKEN" in captured.out